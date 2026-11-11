"""Generate original synthetic inputs and run both classifiers offline."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from .api import AMPLITUDE_HEADER, LABELS, analyze, render_report
from .runtime import FeatureSpec, save_bundle


def write_recording(path, strengths, phase):
    t = np.arange(1 + 100 * len(strengths)) / 50
    band = np.asarray(strengths)[np.minimum((t / 2).astype(int), len(strengths) - 1)]
    a = 20 + band[:, None] * np.sin(2 * np.pi * 2 * t[:, None] + phase + np.arange(107) * .01)
    with path.open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(AMPLITUDE_HEADER)
        writer.writerows(np.column_stack((t, a)))


def run_demo(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    spec = FeatureSpec()
    features, labels = [], []
    for label, strengths in zip(LABELS, ([.1, .2, .15, .3], [3., 4., 3.5, 5.])):
        path = folder / f"fit_{label}.csv"
        write_recording(path, strengths, phase=.2)
        rows = analyze(path)["windows"]
        features.extend(row["features"] for row in rows)
        labels.extend([label] * len(rows))
    frame = pd.DataFrame(features, columns=spec.names)
    forest = RandomForestClassifier(n_estimators=32, random_state=17, n_jobs=1).fit(frame, labels)
    save_bundle(folder / "forest", forest, spec)
    scale = frame.groupby(labels)["htltf_std"].median().mean()
    threshold = folder / "threshold.json"
    threshold.write_text(json.dumps(dict(feature="htltf_std", threshold=float(scale), direction=1)))
    test = folder / "synthetic_eval.csv"
    write_recording(test, [.25, 4.5, .2, 3.7], phase=.9)
    truth = folder / "ground_truth.csv"
    truth.write_text("start_s,label\n0,empty\n2,walking\n4,empty\n6,walking\n")
    results = {}
    for kind, model in [("threshold", threshold), ("bundle", folder / "forest")]:
        result = analyze(test, model=model, model_kind=kind, trust_model=kind == "bundle", ground_truth=truth)
        result["synthetic_demo"] = True
        (folder / f"{kind}-result.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
        (folder / f"{kind}.md").write_text("Synthetic demonstration only.\n\n" + render_report(result))
        results[kind] = result["evaluation"]["confusion_matrix"]
    return {"synthetic_demo": True, "confusion_matrices": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_output_directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(run_demo(args.new_output_directory)))


if __name__ == "__main__":
    main()
