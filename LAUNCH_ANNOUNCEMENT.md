# PHANTOM-Agent v0.2.0 — launch announcement draft

**Status: prepared-for-publication draft; this draft has not itself been posted.** A separate community announcement dated November 13, 2026, is documented in [LAUNCH_EVIDENCE.md](LAUNCH_EVIDENCE.md); the screenshot does not establish that it is this draft or identify its platform/channel or permalink.

I built PHANTOM-Agent for Columbia COMS4995 Agentic Engineering. It analyzes compatible recorded Wi-Fi channel state information (CSI), extracts per-window amplitude or frequency features, and can run a local empty-versus-walking model. Use it as a Python CLI or a Codex skill.

This v0.2.0 usability update came directly from feedback from three users. It adds natural-language examples for first-time users, a concise analysis summary with sample and prediction counts, saved report locations, actionable input/model errors, and stage-by-stage progress. JSON remains machine-readable on stdout.

The synthetic demo runs without Wi-Fi hardware or downloaded data. It checks that the software pipeline works; it does **not** measure real-room accuracy. Classification requires a compatible local model, and Random Forest probabilities are uncalibrated.

Try it: [Repository](https://github.com/shivamgaind-hue/PHANTOM-Agent) · [v0.2.0 release](https://github.com/shivamgaind-hue/PHANTOM-Agent/releases/tag/v0.2.0)

Feedback is welcome on installation, supported recording formats, and clear error messages. Please share only synthetic data or recordings you have permission to share.

**Platform adaptation:** This text can be shortened for Show HN, Reddit, Discord, or LinkedIn. Follow each community's self-promotion and formatting rules. No post has been made on the user's behalf.
