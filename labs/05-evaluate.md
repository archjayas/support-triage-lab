# 05: Evaluate against a baseline

## Learning objective

Measure the assistant against expected labels and compare it with a keyword-only baseline.

## Why this matters

An AI feature should earn its place. Measuring category accuracy, priority accuracy, and needs-human recall shows where the assistant helps and where it needs work.

## Steps

1. Read `data/golden.json` and identify the expected category, priority, and human-review flag for each sample ticket.
2. Complete `classify_baseline` in `starter/app/baseline.py` using transparent keyword rules. It must not call an AI service.
3. Complete `evaluate` in `starter/scripts/run_eval.py`. Run or reuse assistant predictions, score both methods against the golden labels, print the metrics, and save the summary.
4. Run the reference evaluation:

   ```bash
   make eval
   ```

   It may call the configured model for uncached tickets. Completed predictions are cached locally for later runs.
5. Compare the results. If the assistant misses expected cases, inspect the tickets and improve `INSTRUCTIONS` in `app/triage.py`, then evaluate again.

## Check your work

```bash
make check-05
```

The default target is `starter`. Use `make check-05 TARGET=app` to check the reference implementation.

## Troubleshooting

- **Evaluation says `OPENAI_MODEL` is missing or the API request fails.** Configure `.env`, run `make doctor`, and retry. Cached tickets are reused.
- **Scores are unexpectedly low or the run reports missing predictions.** Confirm every ticket has a matching golden row and predictions use the golden ticket IDs and exact label strings.
