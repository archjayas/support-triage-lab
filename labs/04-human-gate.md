# 04: Add the human gate

## Learning objective

Route a draft to a person when triage requests review, the answer has no citations, or confidence is low.

## Why this matters

The help center cannot answer every question, and citations do not guarantee correctness. A clear review gate prevents an uncertain draft from being treated as ready automatically.

## Steps

1. Read `Draft` and `TriageResult` to identify the evidence and review signals available to the gate.
2. Complete `review_reasons` in `starter/app/gate.py`. Return each applicable reason: triage requested review, no citations, or low confidence.
3. Review the CLI flow in `starter/app/answer.py`. When reasons exist, prompt the reviewer to approve, edit, or reject. This teaching app reports the decision but does not send a message.
4. Try both a supported request and an unsupported request using the reference app:

   ```bash
   python -m app.answer --ticket 3
   python -m app.answer --ticket 20
   ```

## Check your work

```bash
make check-04
```

The default target is `starter`. Use `make check-04 TARGET=app` to check the reference gate.

## Troubleshooting

- **An unsupported ticket passes without review.** Ensure missing citations and low confidence each produce a review reason.
- **A cited answer is always routed to review.** Check that the gate only adds the citation and confidence reasons when evidence is missing or confidence is low; triage can still independently request review.
