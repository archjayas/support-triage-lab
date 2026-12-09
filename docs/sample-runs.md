# Sample runs

This page shows what the project's main commands print. Each example is copied from a run on the author's machine, during development in December 2026. Your output will differ in wording and sometimes in labels, because the model can change between runs and versions.

The ticket numbers refer to the table on the [Sample tickets](sample-tickets.md) page. Run these commands from the repository root with the virtual environment active and `.env` configured.

## Setup

### `make kb`

Uploads the nine help articles to a vector store, which is OpenAI's searchable storage for File Search. It runs once and saves the store ID in `.state.json`. Later runs reuse the saved store and print the ID.

```text
Uploaded 9 help articles to the knowledge base.
Saved its ID in <project folder>/.state.json.
```

## Classify a ticket

### `python -m app.triage --ticket 3`

Prints the model's typed result for one ticket: category, priority, sentiment, whether a person should review it, and a short reason.

```json
{
  "category": "sync",
  "priority": "medium",
  "sentiment": "negative",
  "needs_human": true,
  "reason": "User reports syncing issues between devices requiring investigation."
}
```

This run's priority matches the golden label, medium. Its `needs_human` is `true`, but the golden label is `false`. The same ticket got `high` priority in the answer run above, so the labels can change between runs.

## Draft a reply and review it

### `python -m app.answer --ticket 3`

Classifies the ticket, searches the help articles, and drafts a reply. It prints the category and priority, the confidence, the cited files, and the draft. If the review gate applies, it asks for a decision.

```text
Ticket T-003 · sync · high
Confidence: high
Sources: sync.md, offline-mode.md

Draft reply:

Hello,

If your edited notes on your laptop are not showing on your tablet, please ensure both devices are online and the Nimbus Notes app is open to allow syncing. Keep the app open briefly after editing to let changes upload. Also, verify that you are signed in with the same account on both devices. If some notes remain pending sync, try restarting the app while connected to Wi-Fi.

Avoid editing the same note simultaneously on multiple offline devices, as this can cause syncing conflicts. Leaving the app open online until all pending changes finish syncing helps keep your notes up-to-date across devices.

If you continue to experience issues after these steps, please let us know your device types and app versions so we can assist further.

References: sync.md, offline-mode.md

Human review required: triage requested human review
```

This run's triage marked the ticket for review and gave it high priority. The golden labels for T-003 are medium priority and no review, so this run differs from the expected labels. The draft cites the right help articles.

### `python -m app.answer --ticket 17`

Ticket 17 is one of the four tickets the help center does not cover. It is the example of an unsupported request.

```text
Ticket T-017 · other · high
Confidence: high
Sources: troubleshooting.md, sync.md

Draft reply:

Thank you for contacting Nimbus Notes support. I’m sorry to hear about your project issue and deadline. Unfortunately, there is no specific information in our help center regarding restoring deleted projects directly in the app.

As a first step, please ensure your app is fully updated, reconnect to the internet, and sign in to the correct account. Sometimes syncing issues can cause notes to appear missing, and opening the app online briefly can help sync all changes. If you have multiple devices, please check them as well for the latest synced version.

If the project was deleted due to an account issue or accidental deletion, note that permanent deletions cannot be undone once confirmed. Exporting notes regularly is recommended to avoid data loss.

If these steps do not help, please provide your device type, app version, and details on how the issue occurred so the support team can investigate further.

For general troubleshooting, you may find this article helpful: troubleshooting.md and the syncing notes guide: sync.md.

We understand the urgency and appreciate your patience as we look into this.

Human review required: triage requested human review
```

This run shows a weakness in the gate. The draft says the help center has no answer, but it still reports **high** confidence, because confidence only checks whether File Search returned a citation. The deletion and export advice comes from `account-deletion.md` and `export.md`, which are not among the cited sources. The gate sent this draft to review only because triage flagged it. If triage had not flagged it, the draft would have passed the gate.

## Evaluate against the baseline

### `make eval`

Scores the keyword baseline and the assistant against all 20 golden tickets, and saves the results to `eval_results.json`. Completed model predictions are cached in `.eval_cache.json`, so reruns make no new calls for unchanged tickets.

| Metric | Keyword baseline | Assistant |
| --- | ---: | ---: |
| Category accuracy | 85.0% | 95.0% |
| Priority accuracy | 40.0% | 55.0% |
| Needs-human recall | 60.0% | 80.0% |

These numbers come from one run. The baseline was hand-built while reviewing this same dataset, so the comparison is illustrative, not an independent benchmark. See [Evaluate triage against the baseline](how-tos/evaluate-triage.md) for details.
