---
name: phantom-agent
description: Analyze recorded Wi-Fi CSI (channel state information), extract amplitude and FFT features, and classify empty versus walking with compatible local models. Use for local CSI CSV analysis and evaluation against window labels, not live hardware setup.
---

Use the installed `phantom-agent` CLI on the agent's PATH. Check the recording's provenance before choosing a format: `amplitude` expects `time_s,a0,...,a106` in the original ESP32-S3 51 LLTF + 56 HT-LTF carrier order; `s3-raw` expects the original HT20 non-STBC export. Do not infer carrier identity from dimensions or invent timestamps.

- Feature-only: `phantom-agent RECORDING.csv --features combined`. Do not predict without a model.
- Threshold: `phantom-agent RECORDING.csv --model-kind threshold --model THRESHOLD.json`.
- Forest: `phantom-agent RECORDING.csv --model-kind bundle --model BUNDLE_DIR --trust-model`. Use this flag only for a user-authorized, trusted local Joblib model. Check provenance and use its matching feature schema and dependency versions. Report a mismatch instead of bypassing checks.
- For evaluation, append `--ground-truth LABELS.csv` (exact emitted `start_s,label` rows). To save both formats, append `--report REPORT.md > RESULT.json`. Use new output filenames.

Check the command exit status and JSON `status` before using results. Verify window starts, predictions and, when labels are supplied, the reported confusion matrix against the labels. Summarize gaps or dropped rows. Labels are empty and walking; forest probabilities are uncalibrated. Label synthetic results clearly and do not infer real-room performance from them.
