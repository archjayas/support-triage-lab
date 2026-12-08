# AGENTS.md: Support Triage Lab

You are helping build Support Triage Lab, a hands-on lab that teaches developers to build an AI support-ticket triage assistant with the OpenAI Responses API. The finished repo is both a working app and a lab that learners can run on their own.

## What the app does

- Classify an incoming support ticket with structured outputs: category, priority, sentiment, and whether a human should review it.
- Answer the ticket from a small knowledge base using the file search tool, and cite the source docs.
- Gate low-confidence or unsupported answers for human review instead of sending them.
- Evaluate the assistant against a golden dataset and a simple non-AI keyword baseline. The assistant must beat the baseline.

The product in the data is fictional: Nimbus Notes, a note-taking app. Never use real company or customer names.

## Tech and conventions

- Python 3.11+. Use the official `openai` Python SDK and the Responses API.
- Read the model name from the `OPENAI_MODEL` environment variable. Do not hardcode a model. Put a sensible default only in `.env.example`.
- Read the API key from `OPENAI_API_KEY`. Never print, log, or commit it. `.env` is in `.gitignore`.
- Before using an API feature, check the current OpenAI docs (developers.openai.com). If an API shape has changed, follow the docs and note it in `CODEX_LOG.md`.
- Use pytest. Every module has tests that run offline with recorded fixtures (no API calls, no cost). Live tests are marked `@pytest.mark.live` and skipped unless `LIVE=1`.
- Keep functions small and readable. This code will be taught, so favor clarity over cleverness. Add short docstrings that explain why, not just what.
- Use type hints and pydantic models for the structured output schema.

## Repo layout

```
app/            # the solution code (triage, answer, gate, eval)
starter/        # learner starter files with TODOs (same layout as app/)
data/
  tickets.json  # 20 synthetic tickets
  golden.json   # expected category, priority, and needs_human for each ticket
  kb/           # 8 to 10 short Markdown help articles for Nimbus Notes
labs/           # 01-setup.md ... 05-evaluate.md, one module per file
scripts/        # doctor.py, setup_kb.py, run_eval.py
tests/          # offline tests plus fixtures/
.devcontainer/  # Codespaces-ready dev container
```

## Commands (keep these working)

- `make setup`: create the virtual environment and install dependencies.
- `make doctor`: check Python version, dependencies, `OPENAI_API_KEY`, `OPENAI_MODEL`, and API reachability, with a clear fix for each failure.
- `make kb`: create or reuse the vector store for `data/kb/` and save its ID to `.state.json` (idempotent).
- `make test`: offline tests. Must pass with no API key.
- `make check-01` ... `make check-05`: checkpoint tests for each lab module, run against `starter/` by default or `app/` with `TARGET=app`.
- `make eval`: run the golden-set evaluation and print accuracy for the assistant and the baseline.

## Rules

- Make small, focused changes. After each task, run `make test` and fix failures before you stop.
- Summarize what you changed and why at the end of each task, and append a short entry to `CODEX_LOG.md` (task, what you did, anything you were unsure of).
- Do not add services, databases, or frameworks beyond what a task asks for.
- Ask before deleting files or changing the repo layout.
- Write lab text in plain language with short sentences. No em dashes.
