# Release audit — November 11, 2026

> Historical audit for the v0.1.0 candidate. The repository is now public and v0.1.0 is published; see the current v0.2.0 candidate status at the end of this file. Earlier local checks below are historical and do not validate v0.2.0.

## License and release boundary

The November 12 release candidate includes the owner-authorized [MIT license](LICENSE) for first-party contents. See [NOTICE.md](NOTICE.md) and [PUBLIC_RELEASE_REVIEW.md](PUBLIC_RELEASE_REVIEW.md) for provenance and exclusions.

## Real-recording and redistribution review

No reviewed source met both the permission and input-contract requirements. No real recording or external model was used, downloaded for the demo, or added to Git.

| Candidate | Decision |
|---|---|
| [BUET ESP32-S3 CSI](https://github.com/Tahmid-Mahmud-Fahim/esp32-based-presence-and-motion-detection-using-wifi-csi) | Closest match: documented HT20/256-byte captures and original export lineage. No explicit dataset reuse permission verified. Ask authors for analysis and separate redistribution permission. A citation request is not a data license. |
| [RF_ESP32_Dataset](https://zenodo.org/records/23053384) | Publisher lists CC BY 4.0. Prior local audit did not establish timing or matching carrier layout. Attribution cannot solve a format mismatch. |
| [WiMANS](https://github.com/huangshk/WiMANS) | Intel 5300 captures, incompatible layout; CC BY-NC-SA 4.0 per publisher. Keep recordings, annotations and derived weights out. |
| [UFMG ESP32-S3 project](https://github.com/wrlxavier/wifi-csi-presence-detection) | HT40 with 162 retained carriers, not this HT20/107-carrier input contract. |
| [OpenCSI LCN recordings](https://zenodo.org/records/19861032) | The [dataset README](https://zenodo.org/records/19861032/files/README.md?download=1) specifies CC BY 4.0, UDP JSONL and 52 S3 subcarriers. It cannot supply this adapter’s 107-carrier S3 layout. Its occupied-moving labels also include gesturing. |

A useful next real-data test is a consented local recording matching the documented format, with aligned window labels. Verify format and quality first, and report training/evaluation separation. Do not treat synthetic weights as a validated field model.

## Dependencies and security

- The package installs NumPy, pandas, SciPy, scikit-learn and Joblib from package metadata; no third-party wheels are bundled. Installed metadata is primarily permissive BSD-family licensing, with other notices such as MIT, Apache-2.0 and NumPy bundled notices. Keep dependency licenses with any future redistribution and review the exact platform wheels if bundling them.
- `pip check` passed. `uvx pip-audit --disable-pip --no-deps -r requirements-lock.txt` reported no known vulnerabilities for the ten pinned packages on the audit date. This does not cover all versions allowed by the package ranges, the OS, or undisclosed vulnerabilities. The lock records versions, not artifact hashes. Rerun the scan before release.
- CSV and threshold inputs are parsed as data. Joblib is executable deserialization: only pass `--trust-model` for trusted local artifacts. Bundle hash/version/schema checks catch mismatch or corruption; a hash does not establish publisher trust. Never load community-supplied weights blindly.
- Demo artifacts, datasets, model binaries, local environments and common secrets are excluded. A local scan of candidate text and historical blobs found no binaries or common credential patterns. Review the exact release commit and history again before making a repository public. Remove personal paths and unrelated metadata from any shared host trace.
- PR CI uses pinned official actions, a read-only token and synthetic fixtures; it needs no CSI, model downloads, secrets or Codex account. It runs against package dependency ranges; the local lock is for reproduction. Hosted CI has not run because no remote changes were made.

## Maintainer checks

Keep the root and repo-scoped SKILL.md copies synchronized; CI checks equality. Real files are intentional: the symlinked skill was not listed by the tested Codex host. The automated agent demo selects an available model from the signed-in host rather than assuming its configured default works. A successful host listing, an observed skill read, and a successful inference command are recorded separately. Do not substitute a manual file read for discovery evidence.

## November 12 clean-clone check

A fresh local Git clone of release candidate `f220345` in a temporary directory contained no sibling PHANTOM checkout or generated artifacts. On macOS arm64 with Python 3.14.2, a new virtual environment installed the package and pinned dependencies, passed `pip check` and all 14 tests, ran the demo, and ran the installed CLI from outside the checkout. Both synthetic classifiers matched four of four windows. No hardware or Codex login was used for this clone check; native Codex invocation was verified separately in the submission audit. No hosted CI or external tester result is claimed.

The exact candidate index and reachable history were scanned for common credential patterns, personal email strings, absolute home paths and binary payloads. No matches were found. Commit metadata contains the maintainer's GitHub handle and GitHub noreply identity; confirm those are acceptable before publication. This is a scoped scan, not a guarantee that every secret type is absent. A fresh scan of the ten pinned dependencies reported no known vulnerabilities on November 12.

## Current v0.2.0 candidate

GitHub confirms the repository is public and v0.2.0 is published at https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0. Release tag `v0.2.0` points to commit `88075a4348b76f944aa1a5dd905b393de21eae3f`. That code passed a fresh local clone/install, dependency check, 21 tests, synthetic demo, CLI-from-outside-checkout run, and native Codex demo. The configured workflow runs on pull requests only and has no recorded hosted run. Subsequent extra-credit evidence records the external run as maintainer-reported only and includes a screenshot-backed community announcement; attribution and link limitations are detailed in [EXTRA_CREDIT_READINESS.md](EXTRA_CREDIT_READINESS.md) and [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md).
