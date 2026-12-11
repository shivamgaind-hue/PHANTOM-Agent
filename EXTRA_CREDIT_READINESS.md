# COMS4995 extra-credit readiness

## Current evidence-based assessment

| Rubric category | Points available | Current verified points | Evidence and status |
| --- | ---: | ---: | --- |
| Built | 1 | 1 | Public GitHub repository with published [v0.2.0 release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0), installable Python package, understandable README, and MIT license. Repository and release checked December 10–11, 2026. A fresh clone of the release commit installed cleanly, passed dependency checks and 21 tests, and ran the synthetic demonstration. |
| Shipped | 2 | 0 | A prior clean-clone run is recorded in [RELEASE_AUDIT.md](RELEASE_AUDIT.md), but no independent human execution is recorded for this feedback update. External confirmation is pending. |
| Launch | 1 | 0 | Draft only. Actual community post and publication URL are pending in [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md). |
| Listen | 1 | 1 | Three original anonymous responses are preserved verbatim; implementation and test traceability is in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md). Independent successful execution is still awaiting confirmation from the maintainer. |
| **Total currently evidenced** | **5** | **2 / 5** | This is a readiness estimate, not a guaranteed course grade. |

## Verification states

- **Verified:** Repository and [v0.2.0 release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0) are public; license and project files are present. A fresh local clone of the release commit installed on Python 3.14.2, passed `pip check` and all 21 tests, ran the synthetic demo, and ran the installed CLI from outside the checkout. The native Codex demonstration also passed on Python 3.14.2.
- **Maintainer-reported:** Feedback responses were received from three users, as supplied for this project update. Maintainer/Codex runs are internal verification only.
- **Pending external confirmation:** A person other than the creator independently installs and runs v0.2.0; actual community launch publication; hosted CI on the release commit.
- **Course staff confirmation needed:** Confirm the exact submission channel and any additional evidence requirement. No CourseWorks page URL was supplied or verified.

## Before submission

1. The verified commit and v0.2.0 release are published. The workflow is pull-request-only; no hosted run is currently recorded.
2. Ask an independent tester to install and run the demo, then record only their consented, anonymous result in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md).
3. Publish the reviewed announcement to a relevant community and add its real URL to [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md).
4. If a pull request is used to trigger CI, add its actual hosted GitHub Actions URL/result.
5. Submit the public repository at the provided intended URL: https://github.com/shivamgaind-hue/PHANTOM-Agent. The exact CourseWorks assignment URL is not available in this workspace.

See [EXTRA_CREDIT_SUBMISSION.md](EXTRA_CREDIT_SUBMISSION.md) for evidence locations and [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md) for launch tasks.
