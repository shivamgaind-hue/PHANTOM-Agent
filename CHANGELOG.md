# Changelog

## v0.2.0 — User Feedback & Usability Update

This update responds directly to usability feedback from three users:

- Added eight plain-language examples and a concise CLI reference for new CSI and Codex users.
- Added a truthful progress indicator for recording validation, feature extraction, optional classification, and report generation.
- Added a concise terminal summary with input/valid/discarded samples, windows, method, predictions, available probability information, duration, and successfully written report locations.
- Preserved machine-readable JSON on stdout; progress and summaries go to stderr. Added `--quiet`, `--summary`, `--debug`, and `--json-report`.
- Improved actionable errors for missing or malformed inputs, incompatible/missing models, insufficient data, and report output problems.
- Added regression tests for CLI summaries, counts, confidence availability, report paths, feature-only output, errors, progress, quiet behavior, JSON stdout, and skill synchronization.
- Updated both Codex skill copies and added feedback traceability and course-rubric evidence documentation.

### Known limitations

- The input adapter supports the documented 107-carrier amplitude CSV and original ESP32-S3 HT20 non-STBC export only.
- Classification is binary (empty/walking), requires a compatible local model, and does not establish real-world accuracy. Forest probabilities are uncalibrated.
- No independent external execution confirmation or community launch evidence is claimed here.
