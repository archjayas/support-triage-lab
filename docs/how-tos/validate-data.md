# Validate the sample data

The default test run makes no API calls. It checks that ticket and golden files have matching IDs and valid labels, that the help center covers the requested topics, and that unsupported tickets are marked for human review. It also validates saved triage examples, tests `classify` with a mocked API client, checks answer and human-gate behavior using saved examples for one supported and one unsupported ticket, and verifies that KB setup reuses its saved vector-store ID with a fake client.

Run them from the repository root:

```bash
make test
```

To explore the fixtures, open `data/tickets.json`, `data/golden.json`, and the Markdown files in `data/kb/`. Tickets are synthetic. The `kb_answerable` field identifies whether the help center contains enough information to answer the request. The [Sample tickets](../sample-tickets.md) page lists all 20 tickets with their expected labels.

The live fixture recorder is skipped by default. To run it, set `LIVE=1`:

```bash
LIVE=1 .venv/bin/python -m pytest tests/test_triage.py -m live -s
```

This makes three API requests and refreshes the saved examples in `tests/fixtures/triage/`.
