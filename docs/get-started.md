# Get started

## Requirements

- Python 3.11 or newer
- Git and a terminal
- An OpenAI API key and a model available to your account for the live doctor check

The offline tests do not require a key and do not call the API.

## Use GitHub Codespaces

Choose **Code > Codespaces > Create codespace on main** in the repository. The dev container installs Python project dependencies, opens `labs/01-setup.md`, and sets `.venv/bin/python` as the workspace interpreter. Configure `OPENAI_API_KEY` and `OPENAI_MODEL` as Codespaces secrets or in a local `.env`, then begin with `make doctor`.

## Install the project

Clone the repository and install its Python dependencies:

```bash
git clone https://github.com/archjayas/support-triage-lab.git
cd support-triage-lab
make setup
source .venv/bin/activate
```

The setup target creates `.venv` and installs the project, pytest, and its runtime dependencies. Activate it in your shell so `python` uses the project environment.

## Follow the lab lessons

The [Labs guide](labs/index.md) links the five lessons from setup through evaluation. Edit the guided files in `starter/`; compare your work with the complete implementation in `app/`.

Run a module checkpoint as you work. For example:

```bash
make check-02
```

Checkpoints default to `starter/`, run offline, and print a hint when a TODO remains. Add `TARGET=app` to check the reference implementation. Run `make test` for behavioral offline tests.

## Configure the API

Copy the example environment file and add your values:

```bash
cp .env.example .env
```

Set `OPENAI_API_KEY` to your secret key and `OPENAI_MODEL` to a model your account can use. The `.env` file is ignored by Git. Never commit or paste your key into an issue.

## Check your setup

Run the doctor and offline checks:

```bash
make doctor
make test
```

The doctor checks the Python version, required packages, both environment variables, and then makes one small Responses API request. `make test` checks the synthetic data and saved triage and answer examples, tests the classifier and review gate with mocked data, and verifies that KB setup reuses its saved vector-store ID. Tests make no API calls and need no API key.

With the virtual environment active, try classifying one sample ticket:

```bash
python -m app.triage --ticket 3
```

This makes a live API request. Change the ticket number to try a different ticket from `data/tickets.json`.

## Set up the help center and draft a reply

Upload the help articles to a vector store once, then ask Support Triage Lab to draft a reply:

```bash
make kb
python -m app.answer --ticket 3
```

`make kb` saves the vector-store ID in `.state.json` and reuses it on later runs. The answer command searches those articles, shows the cited file names, and asks for approval, an edit, or rejection when the human-review gate is triggered. These commands make live API requests.

## Evaluate the assistant

Run both the keyword baseline and assistant against all 20 expected labels:

```bash
make eval
```

Evaluation calls the configured model for tickets without a cached result. Completed predictions are cached locally in `.eval_cache.json`, and the score table is saved to `eval_results.json`. The metrics are category accuracy, priority accuracy, and recall for tickets that need human review. The baseline itself uses keyword rules and no API calls.

## Preview the documentation site

Install the optional docs dependency and start the local preview:

```bash
.venv/bin/python -m pip install -e '.[docs]'
.venv/bin/mkdocs serve
```

Open the local address printed by MkDocs. To build the static site files, run:

```bash
.venv/bin/mkdocs build
```

To publish with GitHub Pages, configure Pages for the repository and follow the [MkDocs deployment guide](https://www.mkdocs.org/user-guide/deploying-your-docs/). The documentation links to the project repository at <https://github.com/archjayas/support-triage-lab>.
