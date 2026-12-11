# COMS4995 extra-credit readiness

## Current evidence-based assessment

| Rubric category | Points available | Current verified points | Evidence and status |
| --- | ---: | ---: | --- |
| Built | 1 | 1 | Public GitHub repository with published [v0.2.0 release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0), installable Python package, understandable README, and MIT license. Repository and release checked December 10–11, 2026. A fresh clone of the release commit installed cleanly, passed dependency checks and 21 tests, and ran the synthetic demonstration. |
| Shipped | 2 | 2 reported | The maintainer reports that an external tester successfully installed and ran PHANTOM-Agent on the maintainer's laptop. The tester did not use their own device. No supplied terminal transcript is attributable to that tester; included clean-install transcripts are automated Codex v0.1.0 runs. See the [maintainer report](evidence/clean_installation/external_tester_maintainer_report.md) and [evidence index](evidence/clean_installation/README.md). |
| Launch | 1 | 0 | Draft only. Actual community post and publication URL are pending in [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md). |
| Listen | 1 | 1 | Three original anonymous responses are preserved verbatim; implementation and test traceability is in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md). The maintainer reports successful execution by an external tester; the report does not establish the tested version, and no transcript is attributable to the tester. |
| **Total currently evidenced** | **5** | **4 / 5 reported** | Built and Listen are supported by repository/feedback records; Shipped relies on the maintainer's report and may be discounted because the tester used the maintainer's laptop and no transcript is attributable. Launch remains unfulfilled. The tested version was not specified, so a v0.2.0-specific human run is not established. This is not a guaranteed course grade. |

## Verification states

- **Verified:** Repository and [v0.2.0 release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0) are public; license and project files are present. A fresh local clone of the release commit installed on Python 3.14.2, passed `pip check` and all 21 tests, ran the synthetic demo, and ran the installed CLI from outside the checkout. The native Codex demonstration also passed on Python 3.14.2.
- **Maintainer-reported human test:** External tester success on the maintainer's laptop; separate from the three feedback responses. The tested version, identity, OS, date, own-device installation, and specific transcript are not established.
- **Automated Codex evidence:** Archived transcript and environment records are explicitly attributed to Codex and concern v0.1.0. v0.2.0 tests and native skill demo are separately documented as internal automation.
- **Pending:** Community launch publication and URL; hosted Actions result (no run is recorded); confirmation of the tested version or stronger tester evidence if the course requires an independently attributable transcript or the tester's own device.
- **Course staff confirmation needed:** Confirm the exact submission channel and any additional evidence requirement. No CourseWorks page URL was supplied or verified.

## Before submission

1. The verified commit and v0.2.0 release are published. The workflow is pull-request-only; no hosted run is currently recorded.
2. If v0.2.0-specific evidence is needed, confirm the version with the tester or ask them to rerun the demo; record only a consented, anonymous result in [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md).
3. Publish the reviewed announcement to a relevant community and add its real URL to [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md).
4. If a pull request is used to trigger CI, add its actual hosted GitHub Actions URL/result.
5. Submit the public repository at the provided intended URL: https://github.com/shivamgaind-hue/PHANTOM-Agent. The exact CourseWorks assignment URL is not available in this workspace.

See [EXTRA_CREDIT_SUBMISSION.md](EXTRA_CREDIT_SUBMISSION.md) for evidence locations and [LAUNCH_CHECKLIST.md](LAUNCH_CHECKLIST.md) for launch tasks.
