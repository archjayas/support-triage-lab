# Support Triage Lab workshop notes

Use this plan to teach the lab as a 90-minute session. Learners should have Python 3.11 or newer, Git, a terminal, and an OpenAI API key with a model available to their account. Codespaces installs the project dependencies when the workspace is created.

## Before the session

- Ask learners to open the repository in Codespaces or clone it locally.
- Remind them to keep API keys in `.env` or Codespaces secrets. Never put a key in source code, chat, screenshots, or an issue.
- Confirm the account can make API requests and set an appropriate spending limit. `make test` and all `make check-0N` checkpoints are offline; the doctor, classifier, KB upload, and evaluation use the API.
- Have learners open `labs/01-setup.md` and run `make doctor` after configuring `OPENAI_API_KEY` and `OPENAI_MODEL`.

## 90-minute session plan

| Time | Module | Instructor focus and learner activity |
| --- | --- | --- |
| 0–10 min | Setup | Explain what support tickets are and introduce Nimbus Notes, a hypothetical sample app. Learners run `make doctor` and `make check-01`. |
| 10–30 min | Classify | Walk through the Pydantic schema and `responses.parse`. Learners complete the starter classifier, run `make check-02`, and inspect one live result. |
| 30–55 min | Answer | Explain vector-store setup, File Search, and source citations. Learners inspect KB articles, run `make kb`, and try an answerable and unsupported ticket. |
| 55–70 min | Human gate | Discuss why an answer with no source or low confidence needs review. Learners complete the gate and test approve, edit, and reject paths. |
| 70–90 min | Evaluate | Explain the golden labels, keyword baseline, and needs-human recall. Learners inspect `make eval` results and complete the skills check. |

## Common learner errors

| Symptom | Likely cause | What to try |
| --- | --- | --- |
| `make doctor` says a setting is missing | `.env` is absent, in the wrong directory, or not saved | Copy `.env.example` to `.env` at the repository root and set both variable names. |
| Doctor reports `AuthenticationError` | The API key is invalid, expired, or copied with extra characters | Replace the key in `.env`; do not add it to code or share it. |
| Doctor reports `BadRequestError` or model access failure | The configured model is unavailable or does not accept the request | Choose an available model in `OPENAI_MODEL`, then rerun the doctor. |
| A checkpoint fails with a TODO hint | The learner's `starter/` implementation still has its TODO marker | Use the matching `labs/` lesson and rerun that checkpoint. `TARGET=app` checks the reference. |
| Answer CLI asks to run `make kb` | No vector-store ID has been saved | Configure the API, run `make kb` once, and retry. |
| An answer has no citations | The request may not be covered by the KB, or the wrong vector store was used | Check `data/kb/` and `.state.json`; unsupported requests should go to a person. |
| `make eval` is slow or errors partway through | Uncached tickets require API calls | Check API access. Successful ticket predictions are cached and reused when model and instructions are unchanged. |

## Skills check

Ask learners to complete these without looking at the answer key first:

1. Which file defines the allowed output fields for ticket classification, and which API method uses that schema?
2. What does a File Search citation tell a reviewer? Does a citation prove that a draft is correct?
3. Name the three conditions that route a draft to human review.
4. How is needs-human recall calculated from the golden set?
5. Which command runs the offline behavioral tests, and which command evaluates the AI classifier against the keyword baseline?

### Suggested answers

1. `TriageResult` in `app/triage.py`; `responses.parse` uses it as the structured-output schema.
2. It identifies a help-center file used as evidence. It does not guarantee correctness.
3. Triage requested review, the draft has no citations, or confidence is low.
4. The number of expected human-review tickets caught divided by all tickets labeled as needing review.
5. `make test` runs offline tests; `make eval` runs the golden-set comparison and may use the API for uncached tickets.
