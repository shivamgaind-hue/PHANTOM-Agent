# PHANTOM-Agent — COMS4995 Agentic Engineering extra-credit submission

## Project description

PHANTOM-Agent is a reusable skill and local Python tool for analyzing recorded Wi-Fi channel state information (CSI). It takes a supported CSI CSV, extracts amplitude or frequency features over time windows, optionally runs an empty-versus-walking classifier, and evaluates predictions against aligned labels. It produces structured JSON and a readable Markdown report. The standalone CLI does not require an account, Wi-Fi hardware, or the separate PHANTOM AIoT repository.

## What makes it useful

The skill bridges a natural-language request and a deterministic analysis tool. An agent can identify the input contract, choose a model mode, run the CLI, check a machine-readable result, and explain limitations. The same command is usable without an agent and can be tested independently. Unlike guessing an activity from a waveform or fabricating a score, the workflow exposes the preprocessing, per-window features, labels, and confusion matrix.

## Agent integration evidence

Run `./scripts/demo.sh --codex` from the installed environment. The runner makes a fresh consumer repository containing a real, discoverable skill file and synthetic fixtures. It asks the Codex app-server to list installed skills, starts a fresh ephemeral thread, and sends only a natural-language CSI analysis request. The request includes neither a skill mention nor a path to SKILL.md. The host lists `phantom-agent` as an enabled repository skill; the agent independently reads the discovered entry, uses the CLI, and checks the report. The runner checks the host's observed actions separately from the output validation.

Evidence to capture for submission:

1. `host-discovery.json`: native host listing for both checkout and consumer.
2. `prompt.txt`: text-only request used by the fresh session.
3. A reviewed excerpt of `host-turn.jsonl` showing skill read, CLI execution and validation; or a screen recording of those steps. Raw host traces stay local.
4. `consumer/agent-result.json`, `consumer/agent-report.md` and `verification.json`: evaluated output and independent fixture checks.

In the verified run, Codex CLI 0.154.0 with its available `gpt-6-astra` model completed the turn in about 87 seconds. The host recorded a successful read of `.agents/skills/phantom-agent/SKILL.md`, a successful `phantom-agent … --model-kind bundle … --ground-truth … --report agent-report.md` invocation, and a Python check that recomputed the matrix from the supplied labels. The demo runner exited 0. This is native discovery plus an observed skill-driven run, not a transcript of a user directing a file read.

This demonstrates an observed routing decision for one natural-language request. It does not guarantee selection for every prompt or Codex host. See [DEMO.md](DEMO.md) for an explicit-selection fallback and how to label it correctly.

## Test results

- **14 automated tests passed on each of Python 3.11.18 and 3.14.2** on macOS arm64. Python 3.11 was tested in a fresh environment installed from package metadata. Dependency consistency and skill frontmatter validation passed.
- Both local synthetic classifiers predicted **empty, walking, empty, walking**. The confusion matrix in truth-row/prediction-column order (empty, walking) was `[[2, 0], [0, 2]]`. A fresh agent ran the Random Forest CLI, produced JSON and Markdown, and recalculated the matrix from window predictions and the provided labels.
- The fixture is intentionally separable, with separate synthetic fitting and evaluation recordings. These are workflow tests, not field accuracy measurements. No compatible, permission-verified real recording was identified. See [RELEASE_AUDIT.md](RELEASE_AUDIT.md).
- The PR workflow is configured; no remote GitHub Actions run is claimed.

## Limitations

The input contract is narrow: the original ESP32-S3 HT20 export or a verified 107-carrier amplitude CSV. Classification is binary and requires a compatible local model. Joblib requires trusted artifacts and matching versions. Forest probabilities are uncalibrated. There is no verified cross-room accuracy, empty-room false-alarm rate, live hardware support, or hardware fusion claim. Neither CSI data nor trained weights ship with the source.

## GitHub release checklist

- [x] Separate source from AIoT hardware, datasets, trained models and generated artifacts.
- [x] Provide quickstart, skill, reproducible demo, tests, and PR workflow.
- [x] Audit candidate data permissions, dependency snapshot and model loading.
- [ ] Confirm copyright ownership and approve a first-party code license. MIT is recommended; no license was selected.
- [ ] Review source history and any selected evidence for credentials, private data and redistribution rights before publishing.
- [ ] Approve creating/publishing the remote, repository visibility, and release tag. Verify hosted PR tests after approval.

## Community launch checklist

- [x] Draft a [launch announcement](LAUNCH_ANNOUNCEMENT.md) and [demo script](DEMO.md).
- [ ] Record or select a short demo showing host discovery, inference, and validation; review it for private paths or metadata.
- [ ] Add the approved repository link and publish only with owner approval.
- [ ] Invite reproducibility feedback. Ask contributors to share only synthetic or permission-cleared recordings.

## Remaining course requirements

Confirm the current rubric, deadline, submission channel, whether a public URL is required, and any agent-host or recording requirements with course staff. Submit this write-up with the approved repository link or archive and reviewed demonstration evidence. No course credit, deadline, or required platform has been verified here.
