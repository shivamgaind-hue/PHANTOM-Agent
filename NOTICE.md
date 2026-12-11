# Provenance, attribution, and release boundary

PHANTOM-Agent is an individually developed COMS4995 agent integration and Python package maintained by Shivam Gaind. Its CLI, package integration, Codex skill, synthetic fixtures, tests, and release/course documentation are developed for this standalone repository. The agent integration is independent of, and does not modify, the separate PHANTOM AIoT repository.

The PHANTOM signal-processing modules `loading`, `features`, `sampling`, `spectral`, `room_calibration`, `runtime`, and `synthetic` were copied from the AIoT source snapshot `ba869cec0d86d4675b2d1baab6d3a37e3927f63e`. This provenance is retained here. The standalone agent wrapper and integration were developed for PHANTOM-Agent and reuse the original threshold decision rule and scikit-learn inference. See the source repository/history for authorship; this project does not claim those copied modules as wholly original work.

Prior research referenced the BUET ESP32-S3 recordings from Tahmid-Mahmud-Fahim (no explicit reuse license verified), RF_ESP32_Dataset by Mohammed-Baqir (CC BY 4.0), and WiMANS by Huang et al. (ECCV 2024; CC BY-NC-SA 4.0). No measurements, annotations, upstream code, model files, or generated research artifacts from those sources are distributed here. Python dependencies retain their own licenses.

The first-party code, documentation, and original synthetic fixtures distributed with PHANTOM-Agent are covered by [MIT](LICENSE). This grant does not cover external recordings, annotations, pretrained weights, third-party dependencies, or the separate PHANTOM AIoT repository. Commit metadata records the individual maintainer; AI-assisted changes identify the model and Codex harness in commit trailers without rewriting historical attribution.
