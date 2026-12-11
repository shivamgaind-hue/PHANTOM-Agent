# v0.2.0 launch checklist

## Repository release

- [x] Repository is public; checked on December 10, 2026.
- [x] First-party MIT license and provenance boundary are present.
- [x] Prepare natural-language examples, CLI summary, actionable errors and truthful progress.
- [x] Verify final commit `c1309de` from a fresh local clone: Python 3.14.2 install, `pip check`, all 21 tests, synthetic demo, CLI outside the clone, and synchronized skill copies.
- [x] Verify native Codex discovery and execution on the v0.2.0 code path with CLI 0.174.0; synthetic labels and reports matched.
- [x] Review final diff, reachable history, generated artifacts, credentials, paths, datasets, and model binaries; no tracked datasets/models or path/credential matches were found in the candidate.
- [x] Push the verified commit and publish the GitHub v0.2.0 release.
- [ ] Record hosted GitHub Actions results if a pull request is used to trigger the pull-request-only workflow.

## External rubric evidence

- [ ] Ask an independent tester to run the v0.2.0 quickstart without coaching; record only an anonymous, consented result.
- [ ] Publish the reviewed [announcement](LAUNCH_ANNOUNCEMENT.md) to a relevant community, following its rules.
- [ ] Add the real publication link and date to [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md).
- [ ] Confirm the CourseWorks destination and any recording/submission requirements with course staff.

A draft, Codex run, or maintainer run does not complete the independent tester or community launch items.
