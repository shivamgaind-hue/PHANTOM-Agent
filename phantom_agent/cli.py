"""Command-line entry point. JSON remains the only stdout payload."""
import argparse
import json
import pickle
import sys
import time
import traceback
from pathlib import Path

from .api import LABELS, analyze, render_report
from .runtime import FeatureSpec
from .sampling import WindowConfig


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        payload = {"status": "error", "error": f"Invalid command-line arguments: {message}. Run `phantom-agent --help` to see valid options."}
        print(json.dumps(payload))
        self.exit(2)


def _summary(result, elapsed, markdown_path=None, json_path=None):
    quality = result["quality"]
    windows = result["windows"]
    rejected = sum(quality.get("rejected_rows", {}).values())
    lines = [
        "PHANTOM-Agent v0.2.0",
        "-----------------------------------------",
        "Analysis status: complete",
        f"Input: {result['recording']}",
        f"Input samples: {quality.get('rows', quality.get('usable_packets', 0))}",
        f"Valid samples analyzed: {quality['usable_packets']}",
    ]
    if rejected:
        lines.append(f"Discarded samples: {rejected}")
    lines.extend([f"Windows analyzed: {len(windows)}", f"Method: {result['model_kind'] or result['feature_schema']['settings']['mode'] + ' feature analysis'}"])
    if result["model_kind"]:
        counts = {label: sum(w.get("prediction") == label for w in windows) for label in LABELS}
        lines.extend(["Classification results:", f"  Empty:   {counts['empty']} windows", f"  Walking: {counts['walking']} windows"])
        probabilities = [w.get("probabilities") for w in windows]
        if all(isinstance(p, dict) for p in probabilities):
            avg = sum(max(p.values()) for p in probabilities) / len(probabilities)
            lines.append(f"Confidence: {avg:.1%} mean max model probability (uncalibrated)")
        else:
            lines.append("Confidence: unavailable (this classifier does not provide probabilities)")
    else:
        lines.append("Classification: not run (feature-only analysis)")
    lines.append(f"Execution time: {elapsed:.2f} s")
    if markdown_path:
        lines.append(f"Markdown report: {markdown_path}")
    if json_path:
        lines.append(f"JSON report:     {json_path}")
    lines.append("-----------------------------------------")
    return "\n".join(lines)


def _actionable(exc, recording=None, model=None, ground_truth=None):
    message = str(exc)
    if isinstance(exc, FileExistsError):
        return f"Report output path already exists: {message}.\nSuggested fix: choose a new filename; PHANTOM-Agent will not overwrite an existing report."
    if isinstance(exc, FileNotFoundError):
        if recording is not None and not Path(recording).exists():
            return f"Input recording not found: {recording}.\nSuggested fixes: verify the filename and directory, use an absolute path, or run ./scripts/demo.sh to generate sample data."
        if model is not None and not Path(model).exists():
            return f"Model path does not exist: {model}.\nSuggested fix: check the model path or generate a compatible local model with ./scripts/demo.sh."
        if ground_truth is not None and not Path(ground_truth).exists():
            return f"Ground-truth label file not found: {ground_truth}.\nSuggested fix: verify --ground-truth points to an existing readable CSV with start_s,label columns."
        if "metadata" in message.lower() or "threshold" in message.lower() or "random_forest" in message.lower():
            return f"Required model or label file is missing: {message}\nSuggested fix: supply a complete compatible model bundle and verify the optional labels path. See ARCHITECTURE.md."
        return f"Report output could not be written: {message}\nSuggested fixes: use a writable existing directory, choose a new output filename, and check available disk space."
    if isinstance(exc, PermissionError):
        return f"{message}\nSuggested fix: check read/write permissions for the input, model, and report directories."
    if "threshold JSON" in message or "threshold feature" in message:
        return f"{message}\nSuggested fix: provide a valid threshold JSON with feature, finite threshold, and direction (+1 or -1). See EXAMPLES.md."
    if "Joblib" in message or "model" in message.lower() or "schema" in message.lower():
        return f"{message}\nSuggested fix: use a compatible model generated for this feature schema and Python environment; for bundles, add --trust-model only for trusted local files. See ARCHITECTURE.md."
    if "CSV" in message or "carrier" in message or "columns" in message or "Line " in message:
        return f"{message}\nSuggested fix: use the documented time_s,a0,...,a106 amplitude CSV or the supported --format s3-raw export. See ARCHITECTURE.md."
    if "timestamp" in message or "time" in message.lower():
        return f"{message}\nSuggested fix: provide finite, nonnegative, strictly increasing timestamps."
    if "window" in message or "samples" in message:
        return f"{message}\nSuggested fix: capture more samples or adjust --window, --fs, --hop, and --max-gap."
    return f"{message}\nSuggested fix: review the CLI options and input/model contracts in README.md and ARCHITECTURE.md."


def main(argv=None):
    p = JsonArgumentParser(prog="phantom-agent", description="Analyze a supported recorded CSI CSV.")
    p.add_argument("recording", type=Path)
    p.add_argument("--format", choices=("amplitude", "s3-raw"), default="amplitude")
    p.add_argument("--features", choices=("amplitude", "fft", "combined"), default="amplitude")
    p.add_argument("--task", default="empty-walking")
    p.add_argument("--fs", type=float, default=25.)
    p.add_argument("--window", type=float, default=2.)
    p.add_argument("--hop", type=float, default=2.)
    p.add_argument("--max-gap", type=float, default=.25)
    p.add_argument("--model", type=Path)
    p.add_argument("--model-kind", choices=("threshold", "bundle", "legacy-rf"))
    p.add_argument("--trust-model", action="store_true")
    p.add_argument("--ground-truth", type=Path)
    p.add_argument("--report", type=Path, help="write a Markdown report (created only if absent)")
    p.add_argument("--json-report", type=Path, help="also save the JSON result (created only if absent)")
    p.add_argument("--summary", action=argparse.BooleanOptionalAction, default=True,
                   help="print the concise summary to stderr (default; use --no-summary to disable)")
    p.add_argument("--quiet", action="store_true", help="suppress progress and summary on stderr")
    p.add_argument("--debug", action="store_true", help="include a traceback on stderr for errors")
    args = p.parse_args(argv)
    started = time.perf_counter()
    stages = ["Loading and validating CSI recording...", "Extracting signal features..."]
    if args.model:
        stages.append("Running classification...")
    if args.report or args.json_report:
        stages.append("Generating report...")
    step = {"load": 1, "features": 2, "classification": 3}

    def progress(key, message):
        if not args.quiet:
            index = step[key]
            print(f"[{index}/{len(stages)}] {message}", file=sys.stderr)

    try:
        spec = FeatureSpec(mode=args.features, sampling=WindowConfig(args.fs, args.window, args.hop, args.max_gap))
        result = analyze(args.recording, input_format=args.format, spec=spec, task=args.task,
                         model=args.model, model_kind=args.model_kind, trust_model=args.trust_model,
                         ground_truth=args.ground_truth, progress=progress)
        payload = json.dumps({"status": "ok", **result}, allow_nan=False, indent=2)
        markdown_path = json_path = None
        if args.report or args.json_report:
            if not args.quiet:
                print(f"[{len(stages)}/{len(stages)}] Generating report...", file=sys.stderr)
        if args.report:
            with args.report.open("x") as report:
                report.write(render_report(result))
            markdown_path = str(args.report.resolve())
        if args.json_report:
            with args.json_report.open("x") as report:
                report.write(payload + "\n")
            json_path = str(args.json_report.resolve())
        if not args.quiet and args.summary:
            print(_summary(result, time.perf_counter() - started, markdown_path, json_path), file=sys.stderr)
        print(payload)
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError, EOFError, pickle.UnpicklingError) as exc:
        if args.debug:
            traceback.print_exc(file=sys.stderr)
        print(json.dumps({"status": "error", "error": _actionable(exc, args.recording, args.model, args.ground_truth)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
