# Verification and experimental limits

The original PHANTOM suite ran locally: **43 tests passed**. Its code and stored results were preserved. Historical field scores were not rerun, transferred to this project, or used to estimate new performance.

The standalone synthetic demo generates two fitting recordings (four windows per class total) and a separate four-window evaluation recording. It uses 50 Hz synthetic input, 25 Hz resampling, 2-second windows, a feature threshold derived from fitting medians, and a 32-tree Random Forest with seed 17. Both classifiers produced `[[2, 0], [0, 2]]` (true rows, predicted columns: empty, walking). This verifies a software workflow on intentionally separable synthetic signals, not real CSI accuracy. The integration suite checks that fresh demo runs produce identical structured outputs in the tested environment.

The original local binary threshold and forest each executed on four synthetic windows using their original environment. This verified format and model compatibility only. Neither artifact is required or shipped. The new independent environment was built from the package metadata; requirements-lock.txt records the tested dependency versions (Python 3.14, macOS arm64).

No real recording was used for this release candidate: there was no verified redistributable fixture matching the supported input layout. BUET reuse permission remains unresolved; the audited RF_ESP32 snapshots lack verified timing/layout; WiMANS has a different Intel CSI layout. No cross-room evaluation was rerun. The original negative calibration result remains in the AIoT project. No throughput or latency claim is made here.

Reproduce with `python -m phantom_agent.demo NEW_DIRECTORY` and `python -m unittest discover -s tests -v`. Report JSON and Markdown stay local and ignored.
