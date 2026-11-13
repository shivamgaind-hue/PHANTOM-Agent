# Short demonstration script (90-second walkthrough; run the demo first)

1. **0–15 s: Introduce the task.** “PHANTOM-Agent analyzes recorded Wi-Fi CSI. It can extract features without a model, or evaluate empty-versus-walking predictions with a compatible local model.”
2. **15–35 s: Show discovery.** Pre-run `./scripts/demo.sh --codex` and record or replay its output; trim the model wait. Show the host discovery confirmation. Explain that the fresh thread receives only the natural-language task in `prompt.txt`; the runner does not attach a skill mention or tell the agent to read an instruction file.
3. **35–65 s: Show execution and verification.** Open the printed run directory. Show `consumer/agent-report.md`, `consumer/agent-result.json`, and `verification.json`. The four synthetic windows alternate empty and walking; both classes have two correct predictions. The runner independently checks the reported windows and confusion matrix against the fixture.
4. **65–80 s: Close with the boundary.** “This demonstrates agent orchestration and repeatable inference on synthetic input. It does not measure field accuracy or cross-room transfer.”

The host trace is local and ignored. For submission, share a reviewed excerpt or screen recording rather than raw logs with machine paths or unrelated host events. The agent demonstration uses an authenticated Codex session; only the synthetic fixture is used. The standalone CLI runs locally without Codex.

## Interactive fallback

Run `./scripts/demo.sh`, then start Codex in the printed run's `consumer` directory with the same environment on PATH. Use the skill picker to confirm `phantom-agent` is listed, then select it explicitly if automatic routing does not occur. Give it this request:

> Analyze the synthetic Wi-Fi CSI recording demo/synthetic_eval.csv using the trusted Random Forest bundle generated locally in demo/forest and the aligned labels in demo/ground_truth.csv. Evaluate the predictions, check the reported labels and confusion matrix against the supplied labels, and save agent-result.json and agent-report.md in this workspace.

If you use the picker, describe that run as **explicit skill invocation**. If you have to tell the agent where to open SKILL.md, describe it as **manual instruction loading**. A successful direct CLI run is neither.
