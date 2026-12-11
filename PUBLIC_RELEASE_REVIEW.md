# Public repository and release review

## Historical v0.1.0 publication

This repository was published publicly with v0.1.0. GitHub currently reports public visibility and a published `v0.1.0` release. The source boundary and initial publication review below describe that release; they are not approval gates for the now-public repository.

## Provenance and scope

Several signal modules are reused from the PHANTOM AIoT source snapshot identified in [NOTICE.md](NOTICE.md). The standalone agent, CLI integration, tests, synthetic fixtures, package configuration and documentation were developed for this repository. First-party contents are MIT-licensed; the license does not grant rights over external datasets, third-party dependencies or the separate AIoT repository.

No third-party measurements, pretrained weights, or generated research artifacts are shipped. Runtime dependencies are installed separately. Raw recordings, model bundles, reports, environments and native Codex traces are ignored local artifacts.

The v0.1.0 history and local security/dependency review are described in [RELEASE_AUDIT.md](RELEASE_AUDIT.md). That review's pattern checks are limited and do not guarantee every secret type is absent. The current v0.2.0 changes require a final diff and history review before release.

## Current v0.2.0 status

- The source repository is public; v0.2.0 is published at https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0.
- Release tag `v0.2.0` points to verified commit `88075a4348b76f944aa1a5dd905b393de21eae3f`.
- The pull-request-only Actions workflow has no recorded run for this release.
- The separate PHANTOM AIoT repository is not changed.
- Later evidence supplied for the extra-credit audit records an external installation/run as maintainer-reported only (on the maintainer's laptop; version unspecified; no attributable transcript), and a community announcement screenshot with six reactions. The screenshot does not confirm its platform, channel, or permalink. See [TESTER_FEEDBACK.md](TESTER_FEEDBACK.md) and [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md); archived Codex clean-install logs remain automated evidence.
