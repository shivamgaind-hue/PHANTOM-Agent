# Provenance and release boundary

The independently authored PHANTOM modules loading, features, sampling, spectral, room_calibration, runtime and synthetic were copied from the AIoT source snapshot ba869cec0d86d4675b2d1baab6d3a37e3927f63e. The bundle loader now deserializes the exact bytes it hashes. The wrapper reuses the original threshold decision rule and scikit-learn inference.

Prior research referenced the BUET ESP32-S3 recordings from Tahmid-Mahmud-Fahim (no explicit reuse license), RF_ESP32_Dataset by Mohammed-Baqir (CC BY 4.0), and WiMANS by Huang et al. (ECCV 2024; CC BY-NC-SA 4.0). No measurements, annotations, upstream code, model files or generated research artifacts from these sources are distributed here. Python dependencies retain their own licenses.

The first-party code, documentation, and original synthetic fixtures distributed with PHANTOM-Agent are covered by [MIT](LICENSE). This grant does not cover external recordings, annotations, pretrained weights, third-party dependencies, or the separate PHANTOM AIoT repository.
