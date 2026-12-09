# Lab modules

Complete the five modules in order. The full course takes about 90 minutes. Each lesson includes an objective, why the concept matters, numbered instructions, a checkpoint, and troubleshooting help.

The exercises are in `starter/`. The finished examples are in `app/`. Checkpoints default to the starter files and run offline. They look for key implementation signals and report a hint while a TODO remains. For a comparison, add `TARGET=app`. Use `make test` for the behavioral offline test suite.

| Module | Focus | Time | Lesson | Checkpoint |
| --- | --- | ---: | --- | --- |
| 01 Setup | Configure Python and check API access | 10 min | [Open lesson](https://github.com/archjayas/support-triage-lab/blob/main/labs/01-setup.md) | `make check-01` |
| 02 Classify | Return typed labels with structured outputs | 20 min | [Open lesson](https://github.com/archjayas/support-triage-lab/blob/main/labs/02-classify.md) | `make check-02` |
| 03 Answer | Search help articles and cite sources | 25 min | [Open lesson](https://github.com/archjayas/support-triage-lab/blob/main/labs/03-answer.md) | `make check-03` |
| 04 Human gate | Send uncertain drafts for human review | 15 min | [Open lesson](https://github.com/archjayas/support-triage-lab/blob/main/labs/04-human-gate.md) | `make check-04` |
| 05 Evaluate | Compare the assistant with a keyword baseline | 20 min | [Open lesson](https://github.com/archjayas/support-triage-lab/blob/main/labs/05-evaluate.md) | `make check-05` |

## API use and cost

Setup and classification examples use the OpenAI API. The knowledge-base upload and answer flow also make live API requests. Evaluation only calls the model for tickets without a compatible cached prediction. Checkpoints and `make test` run locally, make no API calls, and cost nothing.

Configure `OPENAI_API_KEY` and `OPENAI_MODEL` before live steps. Run `make doctor` first to check your environment. See [Get started](get-started.md) for setup details and [Troubleshooting](troubleshooting.md) for common errors.
