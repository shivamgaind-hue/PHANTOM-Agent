# Clean-installation evidence

This package separates the maintainer-reported external tester run from automated Codex verification. **No transcript is attributed to the external tester.** Both terminal transcripts below are automated v0.1.0 checks. The tester used the maintainer's laptop, not their own device; the tested version is unspecified.

## Contents

| File | Provenance and use |
| --- | --- |
| [external_tester_maintainer_report.md](external_tester_maintainer_report.md) | Maintainer-reported external human installation/execution; no transcript identified. |
| [terminal_log_codex_v0.1.0.txt](terminal_log_codex_v0.1.0.txt) | Automated Codex transcript, including initial errors and successful corrected run. |
| [terminal_log_codex_exact_rerun_v0.1.0.txt](terminal_log_codex_exact_rerun_v0.1.0.txt) | Automated Codex transcript of a second fresh v0.1.0 installation and demo. |
| [environment_details_codex_v0.1.0.txt](environment_details_codex_v0.1.0.txt) | Environment and attribution for the automated checks. |
| [verification_summary_codex_v0.1.0.md](verification_summary_codex_v0.1.0.md) | Sanitized summary of automated v0.1.0 clean-install outcomes and limitations. |
| [codex_run1_result_v0.1.0.json](codex_run1_result_v0.1.0.json), [codex_run1_report_v0.1.0.md](codex_run1_report_v0.1.0.md) | First successful automated synthetic analysis. |
| [codex_run2_result_v0.1.0.json](codex_run2_result_v0.1.0.json), [codex_run2_report_v0.1.0.md](codex_run2_report_v0.1.0.md) | Second successful automated synthetic analysis; byte-identical to run 1. |
| [codex_failed_existing_report_path_v0.1.0.json](codex_failed_existing_report_path_v0.1.0.json) | Genuine report-path collision error; not a successful analysis. |

## Sanitization and limits

Personal home-directory and temporary-cache paths were replaced in copied text. Successful JSON/Markdown outputs contain synthetic data results and no personal paths. The failed JSON's output path was sanitized. A scan found no credentials in the copied files. No screenshot was fabricated.

These terminal records are from v0.1.0 on commit `362ed9fe9ce08afd7a6892294cd5ac21f9635f1f`, not v0.2.0. Current v0.2.0 tests and clean-clone results are summarized in [EXTRA_CREDIT_SUBMISSION.md](../../EXTRA_CREDIT_SUBMISSION.md).
