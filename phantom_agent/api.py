"""Local, offline analysis; see ARCHITECTURE.md for the input contracts."""
import csv
import io
import json
import math
from importlib.metadata import version
from pathlib import Path
import platform

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

from .features import FEATURES
from .runtime import FeatureSpec, batch_features, load_bundle, load_checked_csv
from .loading import Recording

LAYOUT = "esp32s3_ht20_107active_v1"
LABELS = ["empty", "walking"]
AMPLITUDE_HEADER = ["time_s", *[f"a{i}" for i in range(107)]]
LIMITATIONS = [
    "The declared layout must match the original recording; column count alone cannot verify carrier identity.",
    "Gap-aware linear interpolation does not apply an anti-alias filter.",
    "Predictions are model outputs, not verified occupancy or evidence of transfer to another room.",
    "Window metrics are descriptive; overlapping windows are not independent samples.",
    "Only the empty/walking task is supported. Stationary people and furniture movement are outside its scope.",
]


def read_amplitudes(path):
    try:
        stream = Path(path).open(newline="")
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Input recording not found: {path}. Check the filename and directory, or run ./scripts/demo.sh to generate a sample.") from exc
    except PermissionError as exc:
        raise PermissionError(f"Cannot read input recording: {path}. Check file permissions and try again.") from exc
    with stream:
        reader = csv.reader(stream)
        if next(reader, None) != AMPLITUDE_HEADER:
            raise ValueError("Unsupported CSV columns or carrier count. Expected time_s followed by exactly a0 through a106 in documented carrier order; see ARCHITECTURE.md.")
        rows = []
        for line, row in enumerate(reader, 2):
            if len(row) != len(AMPLITUDE_HEADER):
                raise ValueError(f"Line {line}: incorrect carrier/value count; expected 108 values (time_s plus 107 carriers). Verify the recording format.")
            try:
                values = [float(x) for x in row]
            except ValueError as exc:
                raise ValueError(f"Line {line}: missing or nonnumeric timestamp/amplitude. Correct the CSV values and retry.") from exc
            if not all(math.isfinite(x) for x in values) or any(x < 0 for x in values):
                raise ValueError(f"Line {line}: invalid numeric value; timestamps and amplitudes must be finite and nonnegative.")
            if rows and values[0] <= rows[-1][0]:
                raise ValueError(f"Line {line}: invalid timestamp; time_s must increase strictly. Sort or repair the source timestamps.")
            rows.append(values)
    if len(rows) < 2:
        raise ValueError("Empty or insufficient recording: at least two valid samples are required. Capture more data or check the CSV header and rows.")
    data = np.array(rows)
    return Recording(data[:, 0], data[:, 1:], {"usable_packets": len(rows), "rejected_rows": {}})


def threshold_predictions(frame, path, spec):
    if spec != FeatureSpec():
        raise ValueError("Threshold JSON requires the default original amplitude feature schema")
    data = json.loads(Path(path).read_text())
    if not isinstance(data, dict):
        raise ValueError("Expected a threshold JSON object")
    feature, boundary, direction = (data.get(k) for k in ("feature", "threshold", "direction"))
    if (feature not in FEATURES or type(boundary) not in (int, float)
            or not math.isfinite(boundary) or type(direction) is not int or direction not in (-1, 1)):
        raise ValueError("Invalid threshold feature, finite threshold or direction (+1/-1)")
    # Same decision rule as the original PHANTOM binary threshold.
    return np.where(direction * frame[feature] >= direction * boundary, "walking", "empty"), None


def forest_predictions(frame, path, spec, model_kind, trust_model):
    if not trust_model:
        raise ValueError("Joblib can execute code: explicitly authorize only a trusted local model")
    if model_kind == "bundle":
        model = load_bundle(path, spec).model
    else:
        if spec != FeatureSpec():
            raise ValueError("Historical binary forest requires the default amplitude feature schema")
        folder = Path(path)
        meta = json.loads((folder / "metadata.json").read_text())
        config = meta.get("config", {})
        expected = dict(fs=25., window_s=2., hop_s=2., max_gap_s=.25, features=FEATURES,
                        normalization="none", smoothing="none", subcarriers=107, receiver="RX1")
        if any(config.get(k) != v for k, v in expected.items()):
            raise ValueError("Historical forest preprocessing metadata mismatch")
        if (meta.get("python") != platform.python_version()
                or any(meta.get("versions", {}).get(p) != version(p)
                       for p in ("numpy", "pandas", "scikit-learn", "joblib"))):
            raise ValueError("Use the original Python and model dependency versions")
        model = joblib.load(io.BytesIO((folder / "random_forest.joblib").read_bytes()))
    if (not isinstance(model, RandomForestClassifier)
            or list(getattr(model, "feature_names_in_", [])) != list(frame.columns)
            or set(getattr(model, "classes_", [])) != set(LABELS)):
        raise ValueError("Expected a compatible empty/walking Random Forest")
    predictions = model.predict(frame)
    probabilities = model.predict_proba(frame)
    if not np.isfinite(probabilities).all():
        raise ValueError("Model returned nonfinite probabilities")
    return predictions, [dict(zip(model.classes_, map(float, row))) for row in probabilities]


def evaluate_windows(windows, path):
    with Path(path).open(newline="") as stream:
        reader = csv.reader(stream)
        if next(reader, None) != ["start_s", "label"]:
            raise ValueError("Ground truth must have columns start_s,label")
        truth = {}
        for row in reader:
            if len(row) != 2:
                raise ValueError("Malformed ground truth row")
            start, label = float(row[0]), row[1]
            if not math.isfinite(start) or start in truth or label not in LABELS:
                raise ValueError("Ground truth requires unique finite starts and empty/walking labels")
            truth[start] = label
    # Time starts must round-trip exactly; avoid silently scoring shifted labels.
    if set(truth) != {w["start_s"] for w in windows}:
        raise ValueError("Ground truth must match all reported window starts exactly")
    y = [truth[w["start_s"]] for w in windows]
    pred = [w["prediction"] for w in windows]
    return {
        "windows": len(y), "labels": LABELS.copy(),
        "confusion_matrix": confusion_matrix(y, pred, labels=LABELS).tolist(),
        "classification_report": classification_report(y, pred, labels=LABELS, zero_division=0, output_dict=True),
    }


def analyze(recording, *, input_format="amplitude", spec=FeatureSpec(), task="empty-walking",
            model=None, model_kind=None, trust_model=False, ground_truth=None, progress=None):
    if task != "empty-walking":
        raise ValueError("Unsupported task; only empty-walking is available")
    if spec.layout_id != LAYOUT:
        raise ValueError("Unsupported layout; expected the declared 107-carrier ESP32-S3 layout")
    if (model is None) != (model_kind is None) or model_kind not in (None, "threshold", "bundle", "legacy-rf"):
        raise ValueError("Invalid model configuration: supply --model and --model-kind together, using threshold, bundle, or legacy-rf.")
    if ground_truth is not None and model is None:
        raise ValueError("Evaluation requires a classification model")
    if model is not None and not Path(model).exists():
        raise FileNotFoundError(f"Model path does not exist: {model}. Check the path or generate a compatible model with ./scripts/demo.sh.")
    if progress:
        progress("load", "Loading and validating CSI recording...")
    if input_format == "amplitude":
        rec = read_amplitudes(recording)
    elif input_format == "s3-raw":
        rec = load_checked_csv(recording)
    else:
        raise ValueError(f"Unsupported input format: {input_format}. Choose amplitude or s3-raw with --format.")
    if progress:
        progress("features", "Extracting signal features...")
    features = batch_features(rec.time, rec.amplitude, spec)
    if not features:
        raise ValueError("Insufficient samples for a complete analysis window. Capture longer data or adjust --window, --fs, --hop, or --max-gap.")
    frame = pd.DataFrame([row for _, row in features], columns=spec.names)
    windows = [
        {"start_s": float(t[0]), "end_s": float(t[0] + spec.sampling.window_s),
         "features": dict(zip(spec.names, map(float, row)))}
        for t, row in features
    ]
    limits = LIMITATIONS.copy()
    if model is not None:
        if progress:
            progress("classification", "Running classification...")
        if model_kind == "threshold":
            pred, probs = threshold_predictions(frame, model, spec)
            limits.append("Historical threshold JSON has no schema/provenance binding or probability estimates.")
        else:
            pred, probs = forest_predictions(frame, model, spec, model_kind, trust_model)
            limits.append("Forest probabilities are uncalibrated scores, not validated confidence.")
            if model_kind == "legacy-rf":
                limits.append("Historical forest metadata does not bind the model file by hash.")
        for i, row in enumerate(windows):
            row["prediction"] = str(pred[i])
            row["probabilities"] = probs[i] if probs is not None else None
    return {
        "schema_version": 1, "recording": Path(recording).name, "input_format": input_format,
        "task": task, "model_kind": model_kind, "feature_schema": json.loads(spec.schema().token()),
        "quality": {**rec.quality, "observed_span_s": float(rec.time[-1] - rec.time[0]),
                    "gaps_over_limit": int((np.diff(rec.time) > spec.sampling.max_gap_s).sum())},
        "windows": windows, "evaluation": evaluate_windows(windows, ground_truth) if ground_truth is not None else None,
        "limitations": limits,
    }


def render_report(result):
    lines = ["# PHANTOM-Agent recording analysis", "",
             f"Input: {result['input_format']}; usable samples: {result['quality']['usable_packets']}; "
             f"complete windows: {len(result['windows'])}.",
             f"Rejected raw rows: {sum(result['quality']['rejected_rows'].values())}; "
             f"gaps over limit: {result['quality']['gaps_over_limit']}.", ""]
    if result["model_kind"]:
        counts = {label: sum(w["prediction"] == label for w in result["windows"]) for label in LABELS}
        lines.append(f"Model: {result['model_kind']}. Window predictions: {counts['empty']} empty, {counts['walking']} walking.")
    else:
        lines.append("Feature analysis only; no model supplied.")
    if result["evaluation"]:
        metrics = result["evaluation"]
        lines.extend(["", f"Window macro F1: {metrics['classification_report']['macro avg']['f1-score']:.3f}.",
                      f"Confusion matrix (true rows, predicted columns; empty, walking): {metrics['confusion_matrix']}."])
    lines.extend(["", "| Feature | Min | Median | Max |", "| --- | ---: | ---: | ---: |"])
    for feature in result["windows"][0]["features"]:
        values = [w["features"][feature] for w in result["windows"]]
        lines.append(f"| {feature} | {min(values):.5g} | {np.median(values):.5g} | {max(values):.5g} |")
    lines.extend(["", "Limitations:", *["- " + item for item in result["limitations"]]])
    return "\n".join(lines) + "\n"
