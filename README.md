# PHANTOM-Agent

Turn a local Wi-Fi channel state information (CSI) recording into windowed features, empty-versus-walking predictions, and a JSON or Markdown report. Use it as a Python CLI or let Codex select it as a skill. This COMS4995 project is independent of the PHANTOM AIoT hardware project.

## Five-minute quickstart

From the repository root, use Git, Python 3.11 or later, and Bash or zsh. This quickstart is written for macOS/Linux shells. The first install needs access to Python package downloads.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
./scripts/demo.sh
```

The demo generates labeled **synthetic** CSI, fits a local threshold and Random Forest, and prints the location of its JSON and Markdown reports. It uses a new directory each run. No hardware, pretrained model, or Codex login is needed for this step. Expect four evaluated windows and a confusion matrix of `[[2, 0], [0, 2]]` for each classifier. This checks the workflow, not real-world accuracy.

## Sample input and output

The generated `generated/synthetic_eval.csv` has columns `time_s,a0,…,a106` (107 amplitude columns in the documented carrier order). The generator writes 401 samples spanning eight seconds; `generated/ground_truth.csv` gives the expected label at each emitted window start. The demo directory also contains `features.json`, `threshold.json`, and `forest.json` with matching Markdown reports. Generated CSVs, models and reports are intentionally local.

For example, this excerpt from the synthetic Random Forest result shows the first window and the final confusion matrix (rows = truth, columns = prediction; empty, walking):

```json
{
  "status": "ok",
  "model_kind": "bundle",
  "windows": [{"start_s": 0.0, "end_s": 2.0, "prediction": "empty"}],
  "evaluation": {"confusion_matrix": [[2, 0], [0, 2]]}
}
```

The full output includes all four windows, feature values, signal-quality counts and limitations. The two labels cover empty versus walking; they do not distinguish stationary occupancy or furniture movement. There is no validated accuracy claim for real rooms or new hardware.

## Try the Codex skill

With the same virtual environment active and Codex signed in:

```sh
./scripts/demo.sh --codex
```

The script creates an isolated consumer workspace, verifies discovery using Codex's skill list, and sends a natural-language request without a skill mention or an instruction to open the skill file. It checks the agent's CLI call, predictions, and reports. This was tested with Codex CLI 0.154.0; the app-server protocol and available models can vary. See [DEMO.md](DEMO.md) for the live presentation and manual fallback.

The checkout already contains a regular `.agents/skills/phantom-agent/SKILL.md`. To install the skill in another workspace, run the following **from this checkout**, replacing the workspace path:

```sh
workspace="/absolute/path/to/your/workspace"
mkdir -p "$workspace/.agents/skills/phantom-agent"
cp -n SKILL.md "$workspace/.agents/skills/phantom-agent/SKILL.md"
codex -C "$workspace"
```

Keep the environment containing `phantom-agent` on the agent's PATH. Start a new session after installation; use the skill picker for explicit selection. [Official Codex skill guide](https://learn.chatgpt.com/docs/build-skills).

## Analyze your own recording

```sh
phantom-agent recording.csv --features combined --report features.md > features.json
```

Use the supported 107-carrier amplitude CSV or the documented original ESP32-S3 HT20 export (`--format s3-raw`). Carrier order and timestamps must be known. Supply a compatible model for predictions and aligned labels for metrics. Only use `--trust-model` with a trusted, authorized local Joblib bundle; loading it can execute code. No model or dataset ships with the package. See [examples](EXAMPLES.md) and [input and model contracts](ARCHITECTURE.md).

## Tests and release status

```sh
python -m pip check
python -m unittest discover -s tests -v
```

The pull-request workflow installs from package metadata and tests Python 3.11 and 3.14. For the audited macOS arm64/Python 3.14 package set, use `python -m pip install -r requirements-lock.txt .`. A saved forest requires matching runtime versions; generate a new synthetic bundle in your environment rather than copying one from another machine.

This is a local release candidate. See the [submission](EXTRA_CREDIT_SUBMISSION.md), [release audit](RELEASE_AUDIT.md), and [provenance notice](NOTICE.md). The first-party project is [MIT-licensed](LICENSE). Public release still requires owner approval. See [contributing](CONTRIBUTING.md), [launch checklist](LAUNCH_CHECKLIST.md), and [external tester feedback](TESTER_FEEDBACK.md).
