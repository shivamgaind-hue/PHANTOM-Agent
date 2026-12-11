# Independent tester quickstart — PHANTOM-Agent v0.2.0

Thank you for trying the project. The goal is to learn whether someone other than the creator can install and run it without coaching. The Codex portion is optional. Please do not share personal information, credentials, machine paths, raw logs, or recordings without permission.

Use Git, Python 3.11 or later, and Bash or zsh on macOS/Linux. From a clean checkout:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m pip check
python -m unittest discover -s tests -v
./scripts/demo.sh
```

The hardware-free demo generates its own synthetic input and compatible local models. Expect four evaluated windows and a `[[2, 0], [0, 2]]` confusion matrix for both classifiers. This verifies the demo workflow, not real-room accuracy.

For a recording of your own, first verify that it is the documented 107-carrier amplitude CSV or original ESP32-S3 HT20 export. Example feature-only command:

```sh
phantom-agent /path/to/recording.csv --features combined --report analysis.md > result.json
```

The Markdown report path must be a new file in a writable existing directory. Stdout is JSON; progress and the short summary appear on stderr. `--quiet` suppresses terminal messages. Do not run a classifier unless you have a compatible model you trust. Read [README.md](README.md) and [ARCHITECTURE.md](ARCHITECTURE.md) first.

Optional native Codex check: with Codex installed and signed in, run `./scripts/demo.sh --codex`. See [DEMO.md](DEMO.md); this requires an authenticated Codex session.

## Short questionnaire

1. Did install and demo complete without help? If not, where did you get stuck?
2. Which instruction, summary, or error would you improve?
3. If you opted into Codex, did discovery and execution work?

The maintainer should record a result only with consent, using an anonymous identifier in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md). Feedback receipt and independent execution are separate evidence.
