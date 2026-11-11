# PHANTOM-Agent

An offline agent skill and Python package for analyzing Wi-Fi channel state information (CSI) recordings. It is the software-only COMS4995 project, separate from the EECS4764E hardware project. No board, API key, model download, or parent repository is required.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python -m phantom_agent.demo demo-output
phantom-agent demo-output/synthetic_eval.csv --features combined
```

The demo creates its own recordings and trains two local models; it refuses an existing output directory. See [SKILL.md](SKILL.md) for agent installation, [ARCHITECTURE.md](ARCHITECTURE.md) for data/model contracts, and [EXAMPLES.md](EXAMPLES.md) for CLI and Python examples.

Analyze supported 107-carrier amplitude recordings or the documented ESP32-S3 CSV export. Classify **empty versus walking** with a compatible local threshold or Random Forest. Optional window labels yield precision, recall, F1 and a confusion matrix. No weights are bundled. Use a Joblib model only if you trust its source and environment; [scikit-learn explains the execution and compatibility risks](https://scikit-learn.org/stable/model_persistence.html).

This is a local release candidate. See [NOTICE.md](NOTICE.md) for attribution and the pending code-license decision, and [EXTRA_CREDIT_READINESS.md](EXTRA_CREDIT_READINESS.md) for submission steps.

## Use from an agent workspace

Install the package into the Python environment available to your agent. To use this checkout directly as the workspace, the repo-scoped skill is already present. To register the skill in another workspace, copy the root Markdown files (rather than the repo-scoped symlinks):

```sh
source /path/to/PHANTOM-Agent/.venv/bin/activate
mkdir -p .agents/skills/phantom-agent
cp /path/to/PHANTOM-Agent/{SKILL,README,ARCHITECTURE,EXAMPLES,NOTICE,EXTRA_CREDIT_READINESS}.md .agents/skills/phantom-agent/
```

Start the agent with this environment on PATH. In [Codex](https://learn.chatgpt.com/docs/build-skills), look for `$phantom-agent` in the skill picker. For other compatible hosts, use their documented skill location. To recreate the tested dependency set, install with `python -m pip install -r requirements-lock.txt -e .`; that snapshot was tested on macOS arm64 with Python 3.14.
