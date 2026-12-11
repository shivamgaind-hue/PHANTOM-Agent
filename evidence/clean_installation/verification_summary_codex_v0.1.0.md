# Automated clean-installation verification summary

**Attribution:** These transcripts and outputs document automated Codex verification, not the external tester. The recorded release was v0.1.0 at commit `362ed9fe9ce08afd7a6892294cd5ac21f9635f1f`. The environment details explicitly identify Codex as the operator. The exact-procedure rerun transcript is also kept under that automated attribution.

## Environment and result

- macOS 26.6.2, arm64; Python 3.14.2.
- Fresh checkout and virtual environment; package version 0.1.0.
- `pip install .` (and a second `--no-cache-dir` install) completed; `pip check` reported no broken requirements.
- CLI help and the hardware-free synthetic demo ran. The demo used generated synthetic CSI, 401 samples and four windows; threshold and Random Forest confusion matrices were both `[[2, 0], [0, 2]]`.
- Successful result JSON parsed with status `ok`; its matching Markdown report contained the same four-window evaluation. The predictions were empty, walking, empty, walking. Synthetic results are workflow evidence, not real-world accuracy. Forest scores are uncalibrated.
- The transcript preserves an initial incorrect model path and an existing-report-path error, followed by successful corrected runs. These are genuine failed attempts and are not represented as successful analyses.
- Terminal screenshots are absent: the prior verification recorded that Terminal access was denied. None have been fabricated.

## Files

- [First automated transcript](terminal_log_codex_v0.1.0.txt) and [environment details](environment_details_codex_v0.1.0.txt).
- [Exact-procedure automated rerun transcript](terminal_log_codex_exact_rerun_v0.1.0.txt).
- [First successful JSON](codex_run1_result_v0.1.0.json) and [Markdown report](codex_run1_report_v0.1.0.md).
- [Second successful JSON](codex_run2_result_v0.1.0.json) and [Markdown report](codex_run2_report_v0.1.0.md). The two successful output pairs are byte-identical because the synthetic demo is deterministic.
- [Preserved failed output](codex_failed_existing_report_path_v0.1.0.json): this is a report-path collision error, not a classifier result.

## External tester report is separate

The maintainer reports that an external tester successfully installed and ran PHANTOM-Agent on the maintainer's laptop. The tester used that laptop, not their own device. No included transcript has been identified as the tester's transcript; the copied logs above are explicitly automated Codex runs. The human result is therefore recorded separately as maintainer-reported, with no transcript attributed to that tester. See [external tester report](external_tester_maintainer_report.md).

This directory's automated installation evidence is for v0.1.0. Current v0.2.0 verification (21 tests, clean clone, demo and Codex integration) is summarized in the repository's [extra-credit submission](../../EXTRA_CREDIT_SUBMISSION.md) and relates to commits `a00dd3a` through `88075a4`.
