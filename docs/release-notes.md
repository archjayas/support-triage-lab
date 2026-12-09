# Release notes

## Unreleased

- Added structured ticket classification, File Search answer drafts, citation extraction, and human-review routing.
- Added idempotent `make kb` setup and offline fixtures for supported and unsupported answer cases.
- Added local CLI commands for classifying and reviewing sample tickets.
- Added five guided lab lessons, starter files with TODO hints, and offline module checkpoints.
- Added a detailed baseline evaluation guide and updated the README with checkpoint instructions.
- Added a dedicated Labs landing page to the documentation site and shortened the README to point to detailed project docs.
- Added a Python Codespaces dev container and GitHub Actions workflow for offline tests on pushes and pull requests.
- Added a 90-minute instructor plan with common errors and a learner skills check.
- Added a publishable MkDocs documentation site with a branded landing page.
- Added project overview, setup instructions, how-to guides, troubleshooting, and release notes.
- Added a custom Support Triage Lab SVG logo and a link to the GitHub repository.
- Added `make eval`, which scores the assistant and keyword baseline on all 20 golden tickets, caches completed predictions, and saves results to `eval_results.json`.
- Added a keyword baseline classifier and offline tests for the scoring math.
- Improved `make doctor` with specific fixes for rejected API keys and bad requests, and raised its test request to the API's 16-token minimum.
- Added a learner friction log and a project glossary to the documentation.
