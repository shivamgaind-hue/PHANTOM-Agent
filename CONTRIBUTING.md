# Contributing

Try the [quickstart](README.md) before proposing changes. Use a bug report for reproducible failures and developer feedback for first-run friction or feature suggestions. Prefer synthetic inputs that anyone can regenerate.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m pip check
python -m unittest discover -s tests -v
./scripts/demo.sh
```

Keep changes focused and add regression tests for behavior changes. Update the input contract and examples if you change a format or model interface. When editing the skill, keep the root and repo-scoped `SKILL.md` identical and run the agent demo if changing its instructions. In a PR, state what changed, what you ran, and what remains unverified. Separate synthetic checks from real measurements.

Keep credentials, private paths, generated reports, dataset downloads, model weights and raw host logs out of commits and public issues. Coordinate security reports privately with the maintainer; do not post sensitive artifacts. Contributions and redistribution are subject to the project license once approved; see [NOTICE.md](NOTICE.md).
