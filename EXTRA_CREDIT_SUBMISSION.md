# PHANTOM-Agent — COMS4995 Agentic Engineering extra-credit evidence

**Project:** PHANTOM-Agent v0.2.0 — User Feedback & Usability Update
**Repository:** https://github.com/shivamgaind-hue/PHANTOM-Agent
**Release:** https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0
**License:** MIT for first-party project code and documentation; see [NOTICE.md](NOTICE.md) for provenance and boundaries.

PHANTOM-Agent is a Python CLI and Codex skill for processing supported recorded Wi-Fi CSI. It extracts per-window amplitude or frequency-domain features, optionally classifies empty versus walking with compatible local models, and emits machine-readable JSON and readable Markdown. It is an individual project independent of the PHANTOM AIoT hardware repository. No live capture or real-world accuracy is claimed.

## Rubric evidence matrix

| Rubric category | Points | Evidence | Status and limits |
| --- | ---: | --- | --- |
| **Built** | 1 | [Public repository](https://github.com/shivamgaind-hue/PHANTOM-Agent), [README](README.md), [pyproject.toml](pyproject.toml), [MIT license](LICENSE), [skill](SKILL.md), and synthetic CLI/demo tests. | Repository public visibility checked Dec 10, 2026. Local test outcomes belong to this candidate only and are recorded after final verification. |
| **Shipped** | 2 | [Tester quickstart](TESTER_QUICKSTART.md), [feedback traceability](TESTER_FEEDBACK.md), [prior clean-clone audit](RELEASE_AUDIT.md). | **Pending independent confirmation** for v0.2.0. The earlier local clean clone and Codex demo are not external human adoption. |
| **Launch** | 1 | [Announcement draft](LAUNCH_ANNOUNCEMENT.md), [launch evidence](LAUNCH_EVIDENCE.md). | **Pending.** Draft is not a publication; no community URL is claimed. |
| **Listen** | 1 | [Three original anonymous responses and traceability table](TESTER_FEEDBACK.md), [changelog](CHANGELOG.md). | Feedback and resulting code/documentation changes are documented. Independent verification of the changes remains pending. |

## v0.2.0 internal verification

On the maintainer's machine with Python 3.14.2, all 21 unit tests passed and `pip check` reported no broken requirements. The hardware-free demo completed; threshold and locally generated Random Forest predictions matched the four synthetic labels, with matrix `[[2, 0], [0, 2]]` for each. The installed v0.2.0 CLI also ran from a working directory outside the checkout and returned valid JSON for 401 samples and four windows.

The source was also cloned into a fresh local directory and installed into a new Python 3.14.2 virtual environment from package metadata, including its declared dependencies. That clone passed `pip check`, all 21 tests, and the synthetic demo. From a working directory outside the clone, its installed CLI returned JSON status `ok` for 401 samples and four windows.

The native Codex demonstration was run with Codex CLI 0.174.0 and model `gpt-6.2-sol`. The host discovered the skill in the checkout and isolated consumer workspace, executed a natural-language task, and the demo independently checked JSON/Markdown output against synthetic labels. This is internal tool verification only; it is not independent user adoption or real-world accuracy. The configured GitHub Actions workflow is pull-request-only and currently has no recorded runs.

## Evidence classifications

- **Verified facts:** GitHub repository page reports Public; repository contains an MIT license, Python package metadata, CLI, Codex skill, tests, and synthetic demo.
- **Maintainer-reported:** Three user feedback messages were received and provided for this update. The original wording appears verbatim in `TESTER_FEEDBACK.md`.
- **Internal verification:** The 21-test fresh-clone run, `pip check`, synthetic demo, installed CLI-from-outside-checkout run, and v0.2.0 native Codex harness run described above. They do not count as independent human adoption.
- **Pending external confirmation:** Independent v0.2.0 install/run, hosted Actions result for this commit, and a published community announcement.
- **Not verified:** CourseWorks assignment-page URL, grading decision, and any special submission requirements beyond the rubric supplied in the task.

## Reproduction

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m pip check
python -m unittest discover -s tests -v
./scripts/demo.sh
```

For native Codex discovery and execution, see [DEMO.md](DEMO.md) and run `./scripts/demo.sh --codex` from an authenticated Codex CLI environment. The automated test and demo use synthetic recordings only. The synthetic confusion matrix is a workflow check, not validated real-world accuracy.

## Individual work and AI attribution

The agent CLI, packaging, Codex skill integration, synthetic fixtures, tests, and course/release documentation are the independently developed PHANTOM-Agent project work. Several signal-processing modules were copied from the PHANTOM AIoT source snapshot identified in [NOTICE.md](NOTICE.md); that repository remains separate and is not modified by this work. No historical commit authorship is rewritten. This update's commit records the model and harness in explicit Git trailers.

## Submission destination

Intended CourseWorks submission URL supplied for this project: https://github.com/shivamgaind-hue/PHANTOM-Agent. This is the public repository URL, not a verified CourseWorks assignment-page URL. Confirm the assignment location with course staff before submission.
