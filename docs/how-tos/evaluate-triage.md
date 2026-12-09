# Evaluate triage against the baseline

Support Triage Lab scores both an AI classifier and a keyword-only baseline against `data/golden.json`. The golden set contains the expected category, priority, and human-review decision for each sample ticket. The ticket list is on the [Sample tickets](../sample-tickets.md) page, and the output of a recorded run is on the [Sample runs](../sample-runs.md) page.

Run the evaluation from the repository root:

```bash
make eval
```

The table reports category accuracy, priority accuracy, and needs-human recall. Recall answers this question: of the tickets that should reach a person, what fraction did the classifier flag?

The baseline uses readable keyword rules and makes no API calls. The assistant uses the configured `OPENAI_MODEL`. Predictions are saved in the ignored `.eval_cache.json` file, keyed by ticket, model, and triage instructions, so completed calls are reused on later runs. The score summary is written to `eval_results.json`.

The keyword baseline was hand-built while reviewing this same sample dataset, so it may be tuned to it. Treat the comparison below as an illustrative result, not an independent benchmark.

The latest recorded run scored:

| Metric | Keyword baseline | Assistant |
| --- | ---: | ---: |
| Category accuracy | 85.0% | 95.0% |
| Priority accuracy | 40.0% | 55.0% |
| Needs-human recall | 60.0% | 80.0% |

Model results can vary when the model or instructions change. The local evaluation output is the source of truth for your run.
