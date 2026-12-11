#!/usr/bin/env bash
# Run from any directory after installing the package in the active venv.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "${1:-}" in
  ""|--codex) ;;
  *) printf 'Usage: %s [--codex]\n' "$0" >&2; exit 2 ;;
esac
command -v phantom-agent >/dev/null
mkdir -p "$root/artifacts"
run="$(mktemp -d "$root/artifacts/submission-demo.XXXXXX")"
printf 'Demo artifacts: %s\n' "$run"
mkdir -p "$run/consumer/.agents/skills/phantom-agent"
cp "$root/.agents/skills/phantom-agent/SKILL.md" "$run/consumer/.agents/skills/phantom-agent/"
git init -q "$run/consumer"
python -m phantom_agent.demo "$run/generated"
d="$run/generated"
mkdir "$run/consumer/demo"
cp "$d/synthetic_eval.csv" "$d/ground_truth.csv" "$run/consumer/demo/"
cp -R "$d/forest" "$run/consumer/demo/forest"
phantom-agent "$d/synthetic_eval.csv" --features combined --report "$run/features.md" \
  --json-report "$run/features.json" > /dev/null
phantom-agent "$d/synthetic_eval.csv" --model-kind threshold --model "$d/threshold.json" \
  --ground-truth "$d/ground_truth.csv" --report "$run/threshold.md" \
  --json-report "$run/threshold.json" > /dev/null
phantom-agent "$d/synthetic_eval.csv" --model-kind bundle --model "$d/forest" --trust-model \
  --ground-truth "$d/ground_truth.csv" --report "$run/forest.md" \
  --json-report "$run/forest.json" > /dev/null
if [[ "${1:-}" == --codex ]]; then
  python "$root/scripts/codex_demo.py" "$run"
fi
