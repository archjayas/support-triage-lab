# Support Triage Lab

**A hands-on lab for building and evaluating an AI support-ticket assistant with the OpenAI Responses API.**

[![tests](https://github.com/archjayas/support-triage-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/archjayas/support-triage-lab/actions/workflows/tests.yml)

Build an assistant that classifies support tickets, drafts grounded answers from a help center, and routes uncertain cases to a person. Then compare it with a simple keyword baseline.

**Documentation site:** [archjayas.github.io/support-triage-lab](https://archjayas.github.io/support-triage-lab/)

| Time | Level | Requirements | Cost |
| --- | --- | --- | --- |
| About 90 minutes | Intermediate | Python 3.11+, Git, terminal, OpenAI API key and available model for live steps | A few cents for live API steps; tests and checkpoints run offline for free |

## Quick start

### GitHub Codespaces

1. Choose **Code > Codespaces > Create codespace on main**.
2. Wait for dependencies to install. The setup lesson opens automatically.
3. Configure `OPENAI_API_KEY` and `OPENAI_MODEL` as Codespaces secrets or in `.env`, then run:

   ```bash
   make doctor
   ```

See the [Codespaces setup guide](https://archjayas.github.io/support-triage-lab/get-started/#use-github-codespaces).

### Your own machine

```bash
git clone https://github.com/archjayas/support-triage-lab.git
cd support-triage-lab
make setup
cp .env.example .env
# Add OPENAI_API_KEY and OPENAI_MODEL to .env
make doctor
make test
```

Keep `.env` private. `make doctor` makes a small API request; `make test` does not need a key and makes no API calls.

## Lab path

Work through setup, classification, grounded answers, human review, and evaluation in the [Labs guide](https://archjayas.github.io/support-triage-lab/labs/). The lessons are in [`labs/`](labs/); use `starter/` for exercises and `app/` as the completed reference.

## Project documentation

Visit the **[Support Triage Lab documentation site](https://archjayas.github.io/support-triage-lab/)** for the project overview, detailed setup, glossary, how-to guides, troubleshooting, evaluation results, and release notes. The [local preview guide](https://archjayas.github.io/support-triage-lab/get-started/#preview-the-documentation-site) explains how to run the site locally.

**A note on the evaluation:** The keyword baseline was hand-built while reviewing the sample dataset, so it may be tuned to that data. Treat the comparison with the assistant as an illustrative result, not an independent benchmark.

For a live workshop, see [`TEACHING_NOTES.md`](TEACHING_NOTES.md). To report confusion or a blocker, check the [friction log](FRICTION_LOG.md) or [open an issue](https://github.com/archjayas/support-triage-lab/issues). Remove API keys from logs and screenshots before sharing them.

## Authorship

This project was written with AI coding assistants under the author's direction.

- **OpenAI Codex** wrote most of the code, tests, documentation, lab lessons, and starter files. It worked from `AGENTS.md` (the project rules) and `CODEX_TASKS.md` (the task prompts).
- **Claude Code** (Claude Haiku 5.5) helped with planning, repository setup, git commits and history, some documentation edits, and reviewing Codex's output.
- **The author (archjayas)** chose the goal and structure, wrote the rules in `AGENTS.md`, decided on the name, license, and scope, ran the commands, and approved each commit.

Each change was checked with `make test`, a strict docs build, and the checkpoint commands before it was committed. Live API output was recorded on the author's machine and checked against the data. [CODEX_LOG.md](CODEX_LOG.md) records the Codex tasks and the known gaps found in review.

## License and sample data

Nimbus Notes is a hypothetical note-taking app used as the lab's sample product. Its help articles and all sample tickets are invented for practice. The project is released under the [MIT License](LICENSE).
