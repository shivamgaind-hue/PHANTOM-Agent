# Independent tester quickstart

Unzip the approved tester package, then open a terminal in its `PHANTOM-Agent-0.1.0-rc` directory. Use Python 3.11+ and Git on macOS/Linux. The first install downloads dependencies; inference is local and needs no ESP32, original PHANTOM checkout, or Codex account.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m pip check
python -m unittest discover -s tests -v
./scripts/demo.sh
```

The demo prints a fresh artifact directory and generates a threshold and Random Forest in your environment. To run the **included** sample against freshly generated models, run this from the extracted source directory:

```sh
mkdir -p artifacts
run="$(mktemp -d "$PWD/artifacts/tester.XXXXXX")"
python -m phantom_agent.demo "$run/generated"
phantom-agent samples/synthetic_eval.csv --features combined \
  --report "$run/features.md" > "$run/features.json"
phantom-agent samples/synthetic_eval.csv --model-kind threshold \
  --model "$run/generated/threshold.json" --ground-truth samples/ground_truth.csv \
  --report "$run/threshold.md" > "$run/threshold.json"
phantom-agent samples/synthetic_eval.csv --model-kind bundle \
  --model "$run/generated/forest" --trust-model --ground-truth samples/ground_truth.csv \
  --report "$run/forest.md" > "$run/forest.json"
cat samples/expected.json
cat "$run/forest.md"
```

Both classifiers should label the windows at 0, 2, 4 and 6 seconds as empty, walking, empty and walking. Expected confusion matrix: `[[2, 0], [0, 2]]`. The feature-only result should contain 22 features per window; it should not contain predictions. This fixture is synthetic, not a field test. Only use `--trust-model` with the model you just generated or another explicitly trusted artifact.

Optional: with Codex installed and signed in, run `./scripts/demo.sh --codex` and note whether native discovery, execution and validation complete. See [DEMO.md](DEMO.md) for the explicit-selection fallback. If using a Git checkout rather than the tester archive, run the regular demo; the bundled `samples/` directory exists only in the tester archive.

## Short questionnaire

1. Which OS, Python version and optional Codex version did you use?
2. Did installation and the CLI demo succeed without help? How long did it take, or where did it stop?
3. Did the labels and matrix match? If you tried Codex, was discovery automatic, explicit, manual, or unsuccessful?
4. What one change would make the first run clearer?
5. May the maintainer share an anonymized summary of your feedback?

Send only a sanitized answer via an agreed private channel. Leave out credentials, local paths, real recordings and raw host logs. Nobody is counted as a tester until they actually attempt the workflow.
