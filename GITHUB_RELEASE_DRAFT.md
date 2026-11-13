# GitHub release draft — do not publish yet

**Repository description:** Local Wi-Fi CSI analysis for Codex and Python: extract amplitude and FFT features, evaluate empty-versus-walking predictions, and export JSON or Markdown.

**Topics:** `wifi-csi`, `wifi-sensing`, `agent-skills`, `codex`, `python`, `signal-processing`, `scikit-learn`, `motion-classification`, `reproducible-research`

**Proposed tag:** `v0.1.0`  
**Release title:** PHANTOM-Agent v0.1.0 — recorded CSI analysis skill

- Installable Python CLI and repo-scoped Codex skill for supported CSI CSVs.
- Amplitude and FFT feature extraction with timestamp and gap checks; optional empty-versus-walking threshold or Random Forest inference and label-aligned evaluation.
- JSON and Markdown reporting, a hardware-free synthetic demo, and pull-request tests.
- First-party source under MIT. No external datasets, pretrained weights or host traces are included.

The local verification used synthetic data and confirmed the software workflow, including a natural-language Codex run. It does not establish real-room accuracy, cross-room transfer or external adoption. The supported formats are the original ESP32-S3 HT20 export and correctly ordered 107-carrier amplitude CSVs. Joblib bundles must be trusted and compatible with the local environment. See the README for installation and reproduction.

Hosted PR CI and independent feedback are pending. Approve the URL, tag, release text and any attachments before posting.
