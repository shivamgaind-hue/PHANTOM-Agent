# Published GitHub release — v0.2.0

**Repository:** https://github.com/shivamgaind-hue/PHANTOM-Agent
**Tag:** `v0.2.0`
**Release title:** PHANTOM-Agent v0.2.0 — User Feedback & Usability Update
**Release URL:** https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0
**Tagged commit:** `88075a4348b76f944aa1a5dd905b393de21eae3f`

This release responds directly to feedback from three users:

- Adds natural-language example prompts and common CLI workflows for first-time users.
- Prints a concise analysis summary with actual sample/window counts, classification counts, confidence availability, elapsed time, and locations of successfully written reports.
- Keeps JSON machine-readable on stdout while sending truthful processing progress and human summaries to stderr; adds `--quiet`, `--no-summary`, `--debug`, and `--json-report`.
- Provides clearer corrective guidance for invalid inputs, model mismatches, insufficient samples, and report errors.
- Adds regression coverage for these workflows and synchronizes both Codex skill copies.

The synthetic demonstration runs without hardware and checks pipeline behavior only. It is not evidence of real-world accuracy. Supported data layouts, local trusted-model requirements, uncalibrated forest probabilities, and other limitations are documented in the README and architecture guide.

Published after local, clean-clone, test, synthetic-demo, and native skill verification. The configured workflow is pull-request-only and has no recorded runs. No private traces, personal paths, datasets, or model binaries were attached.
