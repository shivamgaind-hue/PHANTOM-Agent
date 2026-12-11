# PHANTOM-Agent v0.2.0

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

## What Can I Ask PHANTOM-Agent?

CSI (channel state information) records how a Wi-Fi signal changes across radio carriers. PHANTOM-Agent reads supported **recorded** data; it does not connect to live Wi-Fi hardware. Install the package and have Codex discover the included skill (or use the CLI commands below). Use only data whose format and carrier order are known.

1. **Analyze a recording:** “Analyze `recording.csv` and summarize its signal quality and complete windows.” PHANTOM-Agent validates the documented CSV, extracts default amplitude features, and reports its sample and window counts. Prerequisite: a `time_s,a0,...,a106` CSV from the documented 107-carrier layout.
2. **Identify movement:** “Using my compatible threshold model, classify the windows in `recording.csv` as empty or walking.” It runs the specified binary model and counts the predictions. Prerequisite: a compatible model file and supported recording; predictions are not verified occupancy.
3. **Extract amplitude features:** “Extract combined amplitude features from `recording.csv` and save `amplitude-report.md`.” It computes per-window amplitude statistics without classification. Prerequisite: supported amplitude CSV; no model needed.
4. **Extract frequency-domain features:** “Extract FFT features from `recording.csv` and explain what each window’s frequency features describe.” It computes spectral features without classification. Prerequisite: supported CSV, valid sampling times, and enough complete window data.
5. **Run classification with a compatible model:** “Classify this recording with my trusted local bundle at `models/forest`, and evaluate it against `labels.csv`.” It checks model schema/runtime compatibility, predicts windows, and computes metrics from exactly aligned labels. Prerequisite: user-authorized trusted bundle, matching feature schema and dependency versions, and optional `start_s,label` rows for evaluation. Forest probabilities are uncalibrated.
6. **Check file compatibility:** “Check whether `recording.csv` matches a supported PHANTOM-Agent input format; do not classify it.” It validates the chosen format and reports actionable header, carrier, timestamp, or sample errors. Prerequisite: a local candidate file and its known provenance; format is never inferred from column count alone.
7. **Generate a readable report:** “Analyze `recording.csv`, save a Markdown report to `reports/session.md` and JSON to `reports/session.json`, and give me the short summary.” It produces the concise stderr summary, machine-readable stdout JSON, and the requested files. Prerequisite: supported input and a writable, not-yet-existing report path inside an existing directory.
8. **Run and explain the synthetic demo:** “Run `./scripts/demo.sh` and explain what the results do and do not show.” It creates artificial recordings/models, executes both classifiers, and describes the four labeled windows. Prerequisite: installed dependencies and Bash or zsh; no hardware or dataset needed. This demonstrates software behavior, not real-world accuracy.

### Common CLI commands

Run these from the repository root after installation. The tool writes JSON to stdout and progress plus a concise summary to stderr; redirecting stdout therefore keeps JSON parseable. Output report paths are printed only after successful writes.

```sh
# Validate and extract combined features, with Markdown and saved JSON reports
phantom-agent recording.csv --features combined \
  --report analysis.md --json-report analysis.json > result.json

# Inspect amplitude or frequency-domain features only
phantom-agent recording.csv --features amplitude
phantom-agent recording.csv --features fft

# Classify with a compatible threshold model and aligned labels
phantom-agent recording.csv --model-kind threshold --model threshold.json \
  --ground-truth labels.csv --report classified.md > classified.json

# Classify with a trusted, version-compatible locally generated bundle
phantom-agent recording.csv --model-kind bundle --model forest --trust-model

# Read the native ESP32-S3 HT20 export instead of the amplitude CSV
phantom-agent capture.csv --format s3-raw --features combined

# Suppress terminal progress and summary; stdout remains JSON
phantom-agent recording.csv --quiet > result.json

# Generate and analyze the synthetic demonstration
./scripts/demo.sh
```

All report paths must be new files. For example, the threshold command needs an existing compatible threshold JSON, while the bundle command needs a matching trusted model generated in the current environment. See [input and model contracts](ARCHITECTURE.md) before applying real recordings.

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

The script creates an isolated consumer workspace, verifies discovery using Codex's skill list, and sends a natural-language request without a skill mention or an instruction to open the skill file. It checks the agent's CLI call, predictions, and reports. The v0.2.0 candidate was verified with Codex CLI 0.174.0 and its available `gpt-6.2-sol` model; app-server protocols and available models can vary. See [DEMO.md](DEMO.md) for the live presentation and manual fallback.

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

The source repository is [public on GitHub](https://github.com/shivamgaind-hue/PHANTOM-Agent). [v0.2.0 is published](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0). See [extra-credit readiness](EXTRA_CREDIT_READINESS.md), the [submission evidence](EXTRA_CREDIT_SUBMISSION.md), [release audit](RELEASE_AUDIT.md), and [provenance notice](NOTICE.md). The first-party project is [MIT-licensed](LICENSE).

## Extra Credit Submission Evidence

The evidence package distinguishes maintainer-reported human testing from automated Codex verification and from the three users' feedback. The archived terminal logs are automated v0.1.0 runs; no log is attributed to the external tester. The tester reportedly used the maintainer's laptop rather than their own device, and the tested version is unspecified.

- [Submission rubric matrix and verification details](EXTRA_CREDIT_SUBMISSION.md)
- [Current readiness assessment](EXTRA_CREDIT_READINESS.md)
- [Clean-installation evidence index and attribution notes](evidence/clean_installation/README.md)
- [Maintainer-reported external tester run](evidence/clean_installation/external_tester_maintainer_report.md)
- [Automated Codex v0.1.0 verification summary](evidence/clean_installation/verification_summary_codex_v0.1.0.md)
- [Automated Codex terminal transcript](evidence/clean_installation/terminal_log_codex_v0.1.0.txt) and [exact-procedure rerun transcript](evidence/clean_installation/terminal_log_codex_exact_rerun_v0.1.0.txt)
- [Codex environment details](evidence/clean_installation/environment_details_codex_v0.1.0.txt)
- Successful [first JSON result](evidence/clean_installation/codex_run1_result_v0.1.0.json) and [Markdown report](evidence/clean_installation/codex_run1_report_v0.1.0.md); [second JSON result](evidence/clean_installation/codex_run2_result_v0.1.0.json) and [Markdown report](evidence/clean_installation/codex_run2_report_v0.1.0.md)
- [Genuine report-path error JSON](evidence/clean_installation/codex_failed_existing_report_path_v0.1.0.json), retained and labeled as a failed attempt
- [Three original user responses and implementation traceability](TESTER_FEEDBACK.md)
- [Community launch evidence and attribution limits](LAUNCH_EVIDENCE.md), including the [announcement screenshot](evidence/launch/community_announcement.png)
- [v0.2.0 changelog](CHANGELOG.md) and [published release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0)
- [Tester quickstart](TESTER_QUICKSTART.md), [launch announcement draft](LAUNCH_ANNOUNCEMENT.md), and [launch evidence status](LAUNCH_EVIDENCE.md)

## User Feedback and Project Evolution

Three users gave feedback on onboarding examples, concise results, and clearer errors/progress. Their original anonymous responses and a per-request implementation/test traceability table are in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md). The responses led to the v0.2.0 prompt guide, summary, report path display, actionable errors, and truthful progress. A separate external tester run is maintainer-reported and used the maintainer's laptop; the version is unspecified and the archived automated Codex logs are not attributed to that tester. A community announcement screenshot dated November 13, 2026, shows the repository link, invitation to test/provide feedback, and six raised-hands reactions; its platform/channel and permalink are unconfirmed. The maintainer also reports posting in r/esp32, with the URL not yet recovered. See [launch evidence](LAUNCH_EVIDENCE.md), [the changelog](CHANGELOG.md), [extra-credit evidence matrix](EXTRA_CREDIT_SUBMISSION.md), and [readiness status](EXTRA_CREDIT_READINESS.md).
