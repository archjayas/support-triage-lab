# Project overview

Support Triage Lab is a hands-on project for developers learning to build and evaluate an AI support-ticket assistant with the OpenAI Responses API. A **support ticket** is a help request from someone using a product. The examples use **Nimbus Notes**, a hypothetical note-taking app. It does not exist. Its users write and edit notes on several devices, sync them to an account, share them, export them, and manage a Plus subscription. In this lab, Nimbus Notes is the sample product: its help articles, support tickets, and expected labels are invented, so you can practice on realistic data without using a real company's product or customers.

> **New to the project?** Start with [Get started](get-started.md) for requirements, installation, API setup, and your first commands.

## What the assistant does

Given a sample support ticket, the reference app follows this flow:

1. **Classify:** `app/triage.py` asks a model for a typed result: topic, urgency, sentiment, whether a person should review it, and a short reason.
2. **Find and draft:** `app/answer.py` searches Nimbus Notes help articles with File Search, drafts a reply from that information, and reports its cited files.
3. **Review:** `app/gate.py` requires a person to review a draft if triage requests it, citations are missing, or confidence is low. The CLI demonstrates approve, edit, and reject choices; it does not send messages to customers.
4. **Evaluate:** `scripts/run_eval.py` compares model classifications with expected labels and a keyword-only baseline. It reports category accuracy, priority accuracy, and needs-human recall.

The implementation is intentionally small and readable. It demonstrates structured outputs, retrieval from a help center, citations, human review, and measurement against a non-AI baseline.

## How to use the repository

There are two ways to work through the project:

- **Complete the lab:** Follow the five lessons in the [Labs guide](labs/index.md), edit the TODOs in `starter/`, and run `make check-01` through `make check-05`. The checkpoints run offline and give hints for unfinished work.
- **See the data and output:** Browse the [Sample tickets](sample-tickets.md) page for the 20 tickets and their expected labels, and the [Sample runs](sample-runs.md) page for what each command prints.
- **Explore the finished app:** Read the corresponding modules in `app/`, run the offline suite with `make test`, and use the live commands described in [Get started](get-started.md). Commands that use the API need `OPENAI_API_KEY` and `OPENAI_MODEL` and may incur usage costs.

`make test` uses saved responses and fake clients, so it runs without an API key. GitHub Actions runs that same offline suite on pushes and pull requests. `make eval`, classification, `make doctor`, KB upload, and answer drafting can make live API requests.

## Repository map

| Path | Purpose |
| --- | --- |
| `app/` | Completed reference implementation for classification, answer drafting, the review gate, keyword baseline, and saved vector-store state. |
| `starter/` | Learner copies with TODO markers and hints. |
| `labs/` | Five step-by-step lessons from setup through evaluation. |
| `data/kb/` | Nine short help articles for the hypothetical Nimbus Notes app, used by File Search. |
| `data/tickets.json` | Twenty synthetic support tickets, including unsupported and urgent examples. |
| `data/golden.json` | Expected category, priority, and human-review labels used for scoring. |
| `scripts/` | Setup doctor, knowledge-base upload, evaluation, and checkpoint commands. |
| `tests/` | Offline behavior, data, scoring, and checkpoint tests plus saved API examples in `fixtures/`. |
| `docs/` | This publishable site, with setup guides, glossary, how-tos, and troubleshooting. |
| `.devcontainer/` | Python environment configuration for GitHub Codespaces. |
| `.github/workflows/` | CI workflow that runs the offline test suite without secrets. |
| `TEACHING_NOTES.md` | 90-minute workshop plan, common errors, and learner skills check. |

The root `Makefile` provides the common setup, test, KB, evaluation, and checkpoint commands. See the [Labs guide](labs/index.md) for checkpoint behavior and [Get started](get-started.md) for the command walkthrough.

## Learning goals

By the end, learners should be able to:

- define a Pydantic schema and request structured model output;
- ground an answer in help articles and inspect its citations;
- route uncertain or unsupported replies to a human;
- score an assistant against expected labels and a keyword baseline.

## Continue

Go to [Get started](get-started.md) to set up the environment and run the first check. For course sequence and timings, see [Labs](labs/index.md).
