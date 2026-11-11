---
name: phantom-agent
description: Analyze local Wi-Fi CSI recordings with PHANTOM-Agent. Extract windowed amplitude or FFT features, run compatible empty-versus-walking models, and evaluate predictions against aligned labels. Use for offline recording analysis, not live hardware setup or unsupported activity classes.
---

Use the installed `phantom-agent` command. See [README.md](README.md) to install the Python package and [EXAMPLES.md](EXAMPLES.md) for commands. For Codex discovery, install this skill folder as `.agents/skills/phantom-agent` in the consuming workspace; retain the linked documentation. The source checkout also includes a repo-scoped entry.

1. Identify the recording format and carrier layout from its provenance. Check [ARCHITECTURE.md](ARCHITECTURE.md) if either is unclear. Do not infer layout from the number of columns or invent timestamps.
2. Run feature analysis first unless the user has already supplied a compatible model and preprocessing settings. No model means no classification. Do not map stationary people or furniture movement onto the supported labels.
3. Use a threshold JSON or a compatible local forest only when its training schema is known. Never pass `--trust-model` for an unknown, downloaded, or unapproved serialized model. If versions or schemas disagree, report the mismatch.
4. Read JSON stdout; a nonzero exit means the analysis failed. Request a Markdown report with `--report` when useful. Evaluate only when supplied labels match every emitted window start. Report dropped rows, gaps, and model limitations; treat forest probabilities as uncalibrated.
5. Label demo results synthetic. Do not use them as evidence of field performance or cross-room generalization.
