# Troubleshooting

## `OPENAI_API_KEY is not set`

Copy `.env.example` to `.env` and add your key, or configure it as a secret in your development environment. Reopen your terminal after changing environment settings. Do not share the key in logs or screenshots.

## `OPENAI_MODEL is not set`

Set `OPENAI_MODEL` in `.env` to a model available to your account. The example file includes a default model name that you can replace if needed.

## The API check fails

Check that the key is valid, the selected model is available to your account, your account can make API requests, and your network can reach the API. The doctor reports the exception type but does not reveal the key.

If the doctor reports a connection or timeout error, check your network, VPN, or proxy settings and run `make doctor` again.

### `AuthenticationError`

OpenAI rejected the API key. Check that `OPENAI_API_KEY` in `.env` is an active API key from the OpenAI API Platform, with no placeholder text, typo, or extra characters. A ChatGPT password is not an API key. If you are unsure whether the key is still active, create a new API key in the API Platform, replace the value in `.env`, save the file, and run `make doctor` again. Never share the key in a support request.

### `BadRequestError`

The key was accepted, but OpenAI rejected the request. The doctor prints the API's detail to help identify the field or value that needs attention. Confirm `OPENAI_MODEL` names a model available to your account and supports the Responses API, then follow the detail printed by `make doctor`.

## A command stops with a quota, billing, or rate-limit error

The account may have used its prepaid credit or reached its monthly spending limit, or the requests may be arriving too quickly. Check the balance and limits on the OpenAI Billing page, add credit or raise the limit if needed, wait a minute if the error is a rate limit, and then rerun the command. The doctor reports these failures as a generic API error, so check the billing page first.

## `make setup` cannot find a compatible Python

Install Python 3.11 or newer and ensure `python3.11`, `python3.12`, or another compatible `python3` is available on your PATH. You can select a specific interpreter with `make setup PYTHON=python3.11`.

## Offline tests cannot start

Run `make setup` to install pytest into the project virtual environment, then run `make test` again. The test suite itself does not need an API key.

## Codespaces setup did not finish

Wait for the `make setup` post-create step to finish. If the terminal reports an install error, rerun `make setup`. After dependencies install, set `OPENAI_API_KEY` and `OPENAI_MODEL`, then run `make doctor` as described in the setup lesson.

## A lab checkpoint reports a TODO

That is expected while working through `starter/`. Follow the hint in the checkpoint output and the matching file under `labs/`. Checkpoints inspect key source signals and run offline. `make test` runs the behavioral offline tests. To compare with the reference implementation, use `make check-02 TARGET=app` (replace `02` with the module number).

## The answer command says to run `make kb`

The help articles have not been uploaded yet. Configure `OPENAI_API_KEY`, then run `make kb` from the repository root. The command creates a vector store, indexes the articles, and saves its ID in `.state.json` for later runs.

## `make kb` says no Markdown articles were found

The command reads the articles from `data/kb/` in the repository. Check that the folder exists and contains the `.md` files. A partial clone or an accidentally deleted folder can cause this error. Restoring the folder from Git fixes it.

## The answer command fails after `make kb` worked before

`make kb` reuses the saved store ID in `.state.json` without checking that the store still exists on OpenAI. If the store was deleted, or the ID came from a different account, the answer command will fail. Delete `.state.json`, run `make kb` again to create a new store, and delete the old store from the OpenAI dashboard if you no longer need it. Be aware that the old store and its uploaded articles remain on OpenAI until you delete them.

## A draft has citations but the help center does not cover the request

The review gate treats citations as evidence, but a citation does not prove the draft is supported. Ticket 17 is an example: the draft said the help center had no answer, yet it reported high confidence and cited two articles. The gate sent it to review only because triage flagged it. Read the cited articles yourself, and treat the four tickets marked `kb_answerable: false` as ones a person should answer.

## A draft has no citations and asks for human review

The answer command only treats File Search citations as evidence. Check that the ticket is covered by an article in `data/kb/`. The four tickets marked `kb_answerable: false` are intentionally unsupported and should be reviewed by a person.

## `make eval` stops partway through

Each successful model prediction is saved in `.eval_cache.json` as soon as it finishes. Fix the cause (usually the key, the model, or the quota), then run `make eval` again. Tickets that already finished are reused, so you won't be charged for them again. If you changed the model or the triage instructions, earlier predictions are not reused.

## Triage results differ from the golden labels

This is expected sometimes. The model's labels can change between runs and models, and the golden labels are the expected answers, not a guarantee of what the model will say. For example, ticket 3 was flagged for review and given high priority in one live run, while its golden labels say medium priority and no review. Compare the evaluation table with `eval_results.json`, and treat small differences as results to explain, not as bugs by default.

## The docs site preview does not start

Install the optional docs tools with `.venv/bin/python -m pip install -e '.[docs]'`, then run `.venv/bin/mkdocs serve` from the repository root. If the command is not found, the docs tools are not installed in the project environment.
