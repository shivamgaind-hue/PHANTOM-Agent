# LinkedIn launch post — draft for approval

For my Columbia COMS4995 Agentic Engineering project, I built **PHANTOM-Agent**, a Python tool and Codex skill for analyzing recorded Wi-Fi channel state information (CSI).

It turns compatible recordings into amplitude and frequency features, runs empty-versus-walking classification with a compatible local model, and produces JSON and Markdown reports. In the demo, a fresh Codex session takes a natural-language request, discovers the skill, runs inference, and checks the predictions against supplied labels.

The demo uses **synthetic data**, so it runs without radio hardware. It verifies the workflow; it does not establish real-room accuracy or transfer across rooms. Input formats are limited, and no pretrained model is bundled.

Try the demo: [approved repository URL]. I’d welcome feedback on first-run setup and the reports, especially from developers trying the skill for the first time.
