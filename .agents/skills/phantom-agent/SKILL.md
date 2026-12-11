---
name: phantom-agent
description: Help a user analyze recorded Wi-Fi CSI (channel state information), extract amplitude and FFT features, validate supported CSV input, classify empty versus walking with compatible local models, and create readable reports. Use for local CSI analysis, not live hardware setup.
---

Use the installed `phantom-agent` CLI on the agent's PATH. If the user is new to CSI, briefly explain that it is a measurement of how a Wi-Fi signal changes across radio carriers. Check the recording's provenance before choosing a format: `--format amplitude` expects `time_s,a0,...,a106` in the original ESP32-S3 51 LLTF + 56 HT-LTF carrier order; `--format s3-raw` expects the original HT20 non-STBC export. Do not infer carrier identity from dimensions or invent timestamps.

- Feature-only: `phantom-agent RECORDING.csv --features combined`. Do not predict without a model. The CLI prints a concise human summary and true progress to stderr; stdout remains JSON. Use `--quiet` to suppress stderr output.
- Threshold: `phantom-agent RECORDING.csv --model-kind threshold --model THRESHOLD.json`.
- Forest: `phantom-agent RECORDING.csv --model-kind bundle --model BUNDLE_DIR --trust-model`. Use this flag only for a user-authorized, trusted local Joblib model. Check provenance and use its matching feature schema and dependency versions. Report a mismatch instead of bypassing checks.
- For evaluation, append `--ground-truth LABELS.csv` (exact emitted `start_s,label` rows). To save both formats, append `--report REPORT.md --json-report RESULT.json`; JSON is also written to stdout. Use new output filenames.

For natural-language requests from beginners, offer or follow a matching workflow: validate a file with the feature-only command; inspect amplitude with `--features amplitude`; inspect FFT features with `--features fft`; classify only when the user has a compatible model; use `./scripts/demo.sh` for the synthetic demonstration. Explain prerequisites before running a model workflow.

Check the command exit status and JSON `status` before using results. Verify window starts, predictions and, when labels are supplied, the reported confusion matrix against the labels. Summarize gaps or dropped rows. Labels are empty and walking; forest probabilities are uncalibrated. Label synthetic results clearly and do not infer real-room performance from them.
