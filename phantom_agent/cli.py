"""Command-line entry point with JSON success and error envelopes."""
import argparse
import json
import pickle
import sys
from pathlib import Path

from .api import analyze, render_report
from .runtime import FeatureSpec
from .sampling import WindowConfig


def main(argv=None):
    p = argparse.ArgumentParser(prog="phantom-agent")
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
    p.add_argument("--report", type=Path)
    args = p.parse_args(argv)
    try:
        spec = FeatureSpec(mode=args.features, sampling=WindowConfig(args.fs, args.window, args.hop, args.max_gap))
        result = analyze(args.recording, input_format=args.format, spec=spec, task=args.task,
                         model=args.model, model_kind=args.model_kind, trust_model=args.trust_model,
                         ground_truth=args.ground_truth)
        payload = json.dumps({"status": "ok", **result}, allow_nan=False, indent=2)
        if args.report:
            with args.report.open("x") as report:
                report.write(render_report(result))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError, EOFError, pickle.UnpicklingError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}))
        return 2
    print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
