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
| **Shipped** | 2 | [Maintainer-reported external tester run](evidence/clean_installation/external_tester_maintainer_report.md), [tester feedback and attribution](TESTER_FEEDBACK.md), [clean-installation evidence index](evidence/clean_installation/README.md). | The maintainer reports that an external tester successfully installed and ran the software, but used the maintainer's laptop rather than their own device. No transcript in the supplied evidence can be attributed to that tester; packaged transcripts are automated Codex v0.1.0 runs. The tested version is unspecified. This supports shipped status as a maintainer report, with limited independent auditability; a v0.2.0-specific human run is not established. |
| **Launch** | 1 | [Screenshot-backed launch evidence](LAUNCH_EVIDENCE.md), [cropped screenshot](evidence/launch/community_announcement.png). | **Potentially supported.** Screenshot shows a November 13, 2026, 11:16 AM community announcement linking the repository, inviting testing/feedback, and receiving six raised-hands reactions. Platform/channel and post permalink are not confirmed. The maintainer separately reports a post in r/esp32, but its URL has not been recovered. Instructor acceptance remains unconfirmed. |
| **Listen** | 1 | [Three original anonymous responses and traceability table](TESTER_FEEDBACK.md), [changelog](CHANGELOG.md). | Feedback and resulting code/documentation changes are documented. Independent verification of the changes remains pending. |

**Potential rubric outcome: 5/5, contingent on instructor acceptance** of the maintainer-reported external tester run for Shipped and the screenshot-backed, relevant community announcement for Launch. The tester used the maintainer's laptop, the version is unspecified, and no transcript is attributable. The launch screenshot shows six reactions but no confirmed platform/channel or announcement permalink; the reported r/esp32 URL is also unrecovered. See the detailed [readiness assessment](EXTRA_CREDIT_READINESS.md).

## v0.2.0 internal verification

On the maintainer's machine with Python 3.14.2, all 21 unit tests passed and `pip check` reported no broken requirements. The hardware-free demo completed; threshold and locally generated Random Forest predictions matched the four synthetic labels, with matrix `[[2, 0], [0, 2]]` for each. The installed v0.2.0 CLI also ran from a working directory outside the checkout and returned valid JSON for 401 samples and four windows.

The source was also cloned into a fresh local directory and installed into a new Python 3.14.2 virtual environment from package metadata, including its declared dependencies. That clone passed `pip check`, all 21 tests, and the synthetic demo. From a working directory outside the clone, its installed CLI returned JSON status `ok` for 401 samples and four windows.

The native Codex demonstration was run with Codex CLI 0.174.0 and model `gpt-6.2-sol`. The host discovered the skill in the checkout and isolated consumer workspace, executed a natural-language task, and the demo independently checked JSON/Markdown output against synthetic labels. This is automated internal verification only; it is not human adoption or real-world accuracy. Separate from that run, the maintainer reports a successful external tester installation and execution on the maintainer's laptop; the tester did not use their own device. No transcript has been attributed to that tester. The configured GitHub Actions workflow is pull-request-only and currently has no recorded runs.

## Evidence classifications

- **Verified facts:** GitHub repository page reports Public; repository contains an MIT license, Python package metadata, CLI, Codex skill, tests, and synthetic demo.
- **Maintainer-reported:** Three user feedback messages were received and provided for this update. The original wording appears verbatim in `TESTER_FEEDBACK.md`.
- **Maintainer-reported human test:** An external tester successfully installed and ran the software on the maintainer's laptop; this is not the tester's own device. The tested version and exact transcript are not identified in the supplied evidence. Do not label the attached Codex transcripts as human testing or imply the tester exercised v0.2.0.
- **Automated Codex verification:** The archived clean-install transcripts and outputs in `evidence/clean_installation/` are v0.1.0 checks. The separate v0.2.0 21-test fresh-clone run, `pip check`, synthetic demo, CLI-from-outside-checkout run, and native Codex harness run are internal automated checks. They do not count as human adoption.
- **Maintainer-supplied launch evidence:** The screenshot-backed community post is distinct from the prepared v0.2.0 announcement draft and from the tester report. The screenshot supports the post content/time and six reactions, but not platform/channel or its public permalink. The r/esp32 post is separately maintainer-reported; its URL is unrecovered.
- **Pending:** Hosted Actions result (workflow is pull-request-only and no run is recorded), instructor acceptance of the tester and launch evidence, and, if v0.2.0-specific or independently auditable human testing is required, confirmation of the tested version or a transcript explicitly attributable to the tester (ideally from their own device). Recover the actual community links if available; do not substitute the repository link in the screenshot for a post permalink.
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

For native Codex discovery and execution, see [DEMO.md](DEMO.md) and run `./scripts/demo.sh --codex` from an authenticated Codex CLI environment. The archived clean-installation transcripts are specifically for v0.1.0; see [their evidence index](evidence/clean_installation/README.md). The automated v0.2.0 tests and demo use synthetic recordings only. The synthetic confusion matrix is a workflow check, not validated real-world accuracy.

## Individual work and AI attribution

The agent CLI, packaging, Codex skill integration, synthetic fixtures, tests, and course/release documentation are the independently developed PHANTOM-Agent project work. Several signal-processing modules were copied from the PHANTOM AIoT source snapshot identified in [NOTICE.md](NOTICE.md); that repository remains separate and is not modified by this work. No historical commit authorship is rewritten. This update's commit records the model and harness in explicit Git trailers.

## Submission destination

Intended CourseWorks submission URL supplied for this project: https://github.com/shivamgaind-hue/PHANTOM-Agent. This is the public repository URL, not a verified CourseWorks assignment-page URL. Confirm the assignment location with course staff before submission.
