# Draft an answer from the help center

Support Triage Lab can draft a reply by searching the Nimbus Notes articles in `data/kb/`. It shows which files support the draft and routes uncertain replies to a person.

## 1. Upload the help articles

Set `OPENAI_API_KEY` in `.env`, then run:

```bash
make kb
```

This creates a vector store, uploads the Markdown articles, waits for indexing, and saves the store ID in `.state.json`. Later runs reuse the saved ID. The upload is a live API operation.

## 2. Classify and draft a reply

With your virtual environment active and `.env` configured, run:

```bash
python -m app.answer --ticket 3
```

The number selects a ticket by its 1-based position in `data/tickets.json`. The [Sample tickets](../sample-tickets.md) page lists all 20 tickets, and the [Sample runs](../sample-runs.md) page shows the output for tickets 3 and 17. The command first classifies it, then uses File Search to draft a concise reply. It prints the ticket's category and priority, the draft, the cited filenames, and the confidence.

## 3. Follow the human-review gate

The draft goes to review if triage requests a person, if it has no citations, or if its confidence is low. The CLI asks the reviewer to approve, edit, or reject the draft. For example, ticket 20 asks about hardware security keys, which the help center does not cover, so it should be routed for review.

Confidence is a simple evidence signal: it is high when File Search returns a citation and low when it returns none. A citation is not a guarantee that the answer is correct, so the separate triage review flag also matters.

The CLI demonstrates the review decision. It does not send email or change a customer account.
