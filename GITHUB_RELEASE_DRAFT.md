# GitHub release draft

**Repository:** https://github.com/shivamgaind-hue/PHANTOM-Agent (public; v0.1.0 release exists)
**Proposed tag:** `v0.2.0`
**Release title:** PHANTOM-Agent v0.2.0 — User Feedback & Usability Update

This release responds directly to feedback from three users:

- Adds natural-language example prompts and common CLI workflows for first-time users.
- Prints a concise analysis summary with actual sample/window counts, classification counts, confidence availability, elapsed time, and locations of successfully written reports.
- Keeps JSON machine-readable on stdout while sending truthful processing progress and human summaries to stderr; adds `--quiet`, `--no-summary`, `--debug`, and `--json-report`.
- Provides clearer corrective guidance for invalid inputs, model mismatches, insufficient samples, and report errors.
- Adds regression coverage for these workflows and synchronizes both Codex skill copies.

The synthetic demonstration runs without hardware and checks pipeline behavior only. It is not evidence of real-world accuracy. Supported data layouts, local trusted-model requirements, uncalibrated forest probabilities, and other limitations are documented in the README and architecture guide.

**Publication status:** Draft only until this exact commit is verified, pushed, and hosted checks are reviewed. Do not attach private host traces, personal paths, datasets, or model binaries.
