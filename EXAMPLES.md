# Example workflows

After setup, generate a fresh synthetic demo directory:

```sh
python -m phantom_agent.demo demo-output
phantom-agent demo-output/synthetic_eval.csv --features combined
phantom-agent demo-output/synthetic_eval.csv --model-kind threshold \
  --model demo-output/threshold.json --ground-truth demo-output/ground_truth.csv \
  --report demo-output/analysis.md
phantom-agent demo-output/synthetic_eval.csv --model-kind bundle \
  --model demo-output/forest --trust-model
```

The last command uses the forest you just fitted locally. For a user-owned historical binary forest, use `--model-kind legacy-rf --model /path/to/local/model-directory --trust-model` only after confirming provenance and matching the original dependency versions. Existing threshold JSON can be supplied directly with `--model-kind threshold` and default settings.

```python
from phantom_agent import analyze, render_report
result = analyze("demo-output/synthetic_eval.csv")
print(render_report(result))
```

For real data, request the recording layout and sample clock before selecting the format. If no model is supplied, return features and quality only. If labels are provided, export them on the emitted window boundaries; do not round starts or guess labels.
