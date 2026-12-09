# Troubleshooting

## `OPENAI_API_KEY is not set`

Copy `.env.example` to `.env` and add your key, or configure it as a secret in your development environment. Reopen your terminal after changing environment settings. Do not share the key in logs or screenshots.

## `OPENAI_MODEL is not set`

Set `OPENAI_MODEL` in `.env` to a model available to your account. The example file includes a default model name that you can replace if needed.

## The API check fails

Check that the key is valid, the selected model is available to your account, your account can make API requests, and your network can reach the API. The doctor reports the exception type but does not reveal the key.

### `AuthenticationError`

OpenAI rejected the API key. Check that `OPENAI_API_KEY` in `.env` is an active API key from the OpenAI API Platform, with no placeholder text, typo, or extra characters. A ChatGPT password is not an API key. If you are unsure whether the key is still active, create a new API key in the API Platform, replace the value in `.env`, save the file, and run `make doctor` again. Never share the key in a support request.

### `BadRequestError`

The key was accepted, but OpenAI rejected the request. The doctor prints the API's detail to help identify the field or value that needs attention. Confirm `OPENAI_MODEL` names a model available to your account and supports the Responses API, then follow the detail printed by `make doctor`.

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

## A draft has no citations and asks for human review

The answer command only treats File Search citations as evidence. Check that the ticket is covered by an article in `data/kb/`. The four tickets marked `kb_answerable: false` are intentionally unsupported and should be reviewed by a person.
