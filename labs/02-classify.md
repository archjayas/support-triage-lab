# 02: Classify tickets with structured outputs

## Learning objective

Use a Pydantic model with the Responses API to return a typed ticket classification.

## Why this matters

Support tools need predictable fields to route work. A schema restricts the model to known categories, priorities, and sentiment values so the rest of the app can use its result safely.

## Steps

1. Read the `Category`, `Priority`, `Sentiment`, and `TriageResult` definitions in `app/triage.py`.
2. In `starter/app/triage.py`, complete `classify(ticket)`. Validate the message, read `OPENAI_MODEL`, call `responses.parse` with `text_format=TriageResult`, and handle a missing parsed result.
3. Keep the request limited to the ticket ID and message. Do not send `topic`, `kb_answerable`, or any golden labels to the model.
4. Run the CLI on a sample ticket:

   ```bash
   python -m app.triage --ticket 3
   ```

   The command uses the reference app. Your starter implementation is checked separately.

## Check your work

```bash
make check-02
```

The default target is `starter`. Use `make check-02 TARGET=app` to check the reference implementation.

## Troubleshooting

- **`OPENAI_MODEL` is missing.** Set it in `.env` and rerun `make doctor`.
- **The response has no parsed result or schema validation fails.** Confirm the request uses `TriageResult` as `text_format` and that every field has a supported type.
