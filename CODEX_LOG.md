
## Authorship and review

**Who wrote what**

- **OpenAI Codex** wrote most of the code, tests, documentation, lab lessons, and starter files. It worked from `AGENTS.md` and `CODEX_TASKS.md`. The task entries below record its work.
- **Claude Code** (Claude Haiku 5.5) helped with planning, repository setup, git commits and history, some documentation edits, and reviewing Codex's output. Its commit messages include a Co-Authored-By line for Claude.
- **The author (archjayas)** chose the goal and structure, wrote the rules in `AGENTS.md`, decided on the name, license, and scope, ran the commands, and approved each commit.

**How it was reviewed**

- Each change was checked with `make test`, a strict docs build, and the checkpoint commands before it was committed.
- Live API output (doctor, classify, answer, and eval) was run on the author's machine. The docs quote that output and say it can change.
- Ticket labels were compared with the golden set, and cited sources were checked against the help articles.

**Known gaps found in review (not fixed)**

- The review gate uses citations as its confidence signal. For ticket 17, the draft admitted the help center had no answer but still reported high confidence. The gate sent it to review only because triage flagged it.
- The triage fixtures for T-001, T-012, and T-017 have not been confirmed as live recordings. The answer fixtures for T-001 and T-020 are hand-written.
- Live triage disagrees with the golden labels on some tickets. For ticket 3, the review flag differs, and the priority changed between runs.
- The keyword baseline was hand-built while reviewing the same dataset, so the comparison is illustrative.
- The learner pass in a fresh Codespace has not been done.

---

- **Task:** Add project README
- **Codex did:** Added a project landing page based on the requested outline and marked planned modules and commands as not yet implemented.
- **I corrected:** n/a
- **Unsure about:** GitHub username and published repository URL are placeholders.
- **Update:** Resolved. The README and docs now use the published repository URL, and the repository is public.

- **Task:** Add publishable project documentation
- **Codex did:** Added a MkDocs site with overview, getting started, how-to guides, troubleshooting, release notes, a branded landing page, and an SVG logo. Used the repository's configured GitHub remote for links.
- **I corrected:** n/a
- **Unsure about:** Chose “Nimbus Triage Lab” as the public-facing name; the README still uses “Support Triage Lab.”

- **Task:** Describe the repository in README
- **Codex did:** Expanded the project structure section to cover each source folder, notable root files, and which directories are reserved for planned work.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Improve documentation landing page navigation and paths
- **Codex did:** Switched the site to Material for MkDocs with horizontal top tabs and a repository link, and organized the landing page into beginner and experienced-builder sections with focused cards.
- **I corrected:** n/a
- **Unsure about:** The app implementation is not present yet, so advanced-user links focus on the available data and setup checks.
- **Update:** Resolved. The app, starter, labs, and checkpoints are now implemented.

- **Task:** Add local site preview instructions and README link
- **Codex did:** Documented how to install the optional docs tools and run `mkdocs serve`; added a landing-page button to the rendered repository README.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Reduce landing banner height
- **Codex did:** Reduced banner padding, logo size, heading scale, and CTA spacing while keeping the responsive layout.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Make the project logo more playful
- **Codex did:** Redrew the SVG as a smiling cloud mascot holding a checked support ticket, with bright sparkles and a warm gradient background.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Make the logo more symmetrical and cute
- **Codex did:** Centered and straightened the ticket, mirrored the cloud face and decorations, and softened the pastel colors.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Redesign the logo as a panda with a ticket
- **Codex did:** Replaced the cloud mascot with a symmetrical panda face and a foreground ticket card labeled “TICKET.”
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Rename the public project brand to Ticket Panda
- **Codex did:** Updated the README, docs site, overview, release notes, and panda logo title; retained `support-triage-lab` as the GitHub repository and package slug.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Add project friction log and API documentation references
- **Codex did:** Created `FRICTION_LOG.md` with a learner report template, official Responses/structured outputs/file search references, and guidance links for Codex CLI and `AGENTS.md`. Linked the log from the README and docs site.
- **I corrected:** n/a
- **Unsure about:** No learner friction entries have been reported yet.

- **Task:** Link OpenAI public documentation from the landing page
- **Codex did:** Added a dedicated landing-page section linking the OpenAI API docs, Responses reference, Structured Outputs guide, and File Search guide.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Clarify landing-page quick start and move API links
- **Codex did:** Added a titled local setup section, explained each command and the current project limits, and moved the OpenAI references under a bottom “See also” section.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Clarify the landing-page introduction
- **Codex did:** Named Ticket Panda as the lab and Nimbus Notes as the fictional product used in its examples.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Make the landing-page introduction beginner-friendly
- **Codex did:** Rephrased the opening as a conversational explanation of sorting help messages, looking up answers, and asking a person when unsure.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Explain support-ticket terminology and fictional product examples
- **Codex did:** Defined support tickets as help requests from product users who are stuck, and explained Nimbus Notes provides consistent made-up details for practice.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Rename landing-page introduction section
- **Codex did:** Changed the section heading from “Choose your path” to “Introduction.”
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Add a project glossary
- **Codex did:** Added plain-language definitions for support, AI, search, and evaluation terms; linked it from the docs navigation and beginner landing-page cards.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Clarify AuthenticationError from the setup doctor
- **Codex did:** Added a specific fix message for rejected API keys, documented the recovery steps, and recorded the reported setup friction without storing credentials.
- **I corrected:** n/a
- **Unsure about:** The learner still needs to confirm or replace their local API key.

- **Task:** Fix the doctor's BadRequestError
- **Codex did:** Checked the current Responses API reference, found that `max_output_tokens` has a minimum of 16, raised the doctor's limit from 8 to 16, and added API detail for future bad requests. Updated troubleshooting and the friction log.
- **I corrected:** n/a
- **Unsure about:** The learner should rerun `make doctor` to confirm the fix with their selected model.

- **Task:** Document `scripts/doctor.py`
- **Codex did:** Added a fuller module docstring and comments explaining environment loading, local checks, secret handling, network-call gating, request limits, and error handling.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Implement ticket triage with structured outputs
- **Codex did:** Added category, priority, and sentiment enums; a Pydantic `TriageResult`; `responses.parse` classification; a ticket-number CLI; and offline tests using three live-recorded fixtures (T-001, T-012, T-017). Updated the README and docs with the new command.
- **Update:** The triage fixtures are not confirmed as live recordings. They may be hand-written, so re-record them with `LIVE=1` before relying on them.
- **I corrected:** n/a
- **Unsure about:** The recorded results are examples from one live model run; later model versions may classify borderline cases differently.

- **Task:** Document `app/triage.py`
- **Codex did:** Expanded module, model, function, and CLI docstrings; added comments explaining how the Pydantic schema is used and why dataset labels are omitted from model input.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Document the current `make test` coverage
- **Codex did:** Updated the getting-started, landing, overview, and data validation docs to describe fixture checks, the mocked classifier test, and the opt-in live recorder accurately.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Add one-click copying for documentation code blocks
- **Codex did:** Enabled Material for MkDocs' built-in `content.code.copy` feature for all fenced code blocks.
- **I corrected:** n/a
- **Unsure about:** None.

- **Task:** Add knowledge-base answers and the human gate
- **Codex did:** Added idempotent `make kb` setup with saved vector-store state, File Search answer drafting with citation extraction, confidence based on citations, gate routing, and an interactive approve/edit/reject path. Added offline recorded-response fixtures and mocked setup tests, then updated the README and docs.
- **I corrected:** n/a
- **Unsure about:** The live KB upload and answer CLI were not run; `make kb` would create a remote vector store. API shapes were checked against the current File Search and Responses references.
- **Update:** `make kb` has since run once on the author's account. The answer CLI was run for tickets 3 and 17. Ticket 17 gave a high-confidence draft even though the help center had no answer, and the gate sent it to review only because triage flagged it. The answer fixtures for T-001 and T-020 are hand-written, not recorded.

- **Task:** Document the new Python modules and update project documentation
- **Codex did:** Added explanatory docstrings and comments for vector-store state, File Search answer drafting, citation extraction, the review gate, and KB setup. Updated the README and site pages to describe the implemented answer workflow, current test coverage, Codespaces setup, and the help-center how-to.
- **I corrected:** None.
- **Unsure about:** CI, evaluation, and learner checkpoints remain planned, as noted in the README.
- **Update:** CI, evaluation, and the checkpoints are now implemented, and CI passes on `main`. The learner pass has not been done yet.

- **Task:** Evaluate assistant triage against a keyword baseline
- **Codex did:** Added the keyword classifier, golden-set scoring runner, per-ticket cache keyed by model and instructions, `make eval`, and offline scoring tests. The live 20-ticket run produced baseline/assistant scores of category accuracy **85%/95%**, priority accuracy **40%/55%**, and needs-human recall **60%/80%**. The assistant beat the baseline on all three measures, so no instruction change was needed. Updated the README and site documentation with the command, cache behavior, metrics, and results.
- **I corrected:** None.
- **Unsure about:** Live model scores may shift when the model or triage instructions change; the local `eval_results.json` records each run.

- **Task:** Add evaluation terms to the project glossary
- **Codex did:** Defined golden-set labels, the keyword baseline, prediction cache, evaluation workflow, and needs-human recall in plain language. Updated the baseline entry to describe the implemented evaluator.
- **I corrected:** None.
- **Unsure about:** None.

- **Task:** Document `scripts/run_eval.py`
- **Codex did:** Expanded the module and function docstrings to explain evaluation inputs and outputs, metric denominators, cache invalidation, partial-run recovery, and which predictions use the API. Added comments for the major steps in the evaluation flow.
- **I corrected:** None.
- **Unsure about:** None.

- **Task:** Audit documentation across Python files
- **Codex did:** Checked all Python modules, classes, functions, and test helpers for docstrings. Added missing descriptions to data-shape tests and fake-client helpers; all Python modules and definitions now have docstrings.
- **I corrected:** None.
- **Unsure about:** None.

- **Task:** Confirm README and docs reflect the implemented evaluator
- **Codex did:** Audited the README and docs for stale evaluation status and corrected the overview sentence that still described evaluation as future work.
- **I corrected:** None.
- **Unsure about:** Live evaluation scores can vary by model; current sample results are identified as one run.

- **Task:** Turn Ticket Panda into a five-module lab
- **Codex did:** Added five lessons with objectives, rationale, numbered steps, checkpoints, and two common troubleshooting items each. Copied the app modules into `starter/` and replaced key logic with focused TODOs and hints. Added offline source checkpoints with helpful starter failures, `make check-01` through `make check-05`, tests for both app success and starter guidance, and README/site links to the lessons.
- **I corrected:** None.
- **Unsure about:** Checkpoints verify required implementation signals in source and explain remaining TODOs; full behavioral coverage remains in the offline app tests.

- **Task:** Align the README and documentation with the completed lab modules
- **Codex did:** Audited for stale planned-work language, corrected Codespaces status, linked the five lessons in the README, documented starter/reference checkpoint usage and the source-check versus behavioral-test distinction, and refreshed the site overview, landing, getting-started, troubleshooting, and release notes.
- **I corrected:** None.
- **Unsure about:** Codespaces configuration and instructor workshop notes remain planned.
- **Update:** The Codespaces configuration now exists. It has not been tested by a learner in a fresh Codespace.

- **Task:** Explain checkpoint and lab terminology in the glossary
- **Codex did:** Added plain-language definitions for lab modules, starter code, reference implementation, TODOs, checkpoints, source checks, behavioral tests, fixtures, CLI, environment variables, API keys, and models.
- **I corrected:** None.
- **Unsure about:** None.

- **Task:** Prepare Codespaces, CI, and instructor materials
- **Codex did:** Added a Python 3.12 dev container that installs dependencies and opens the setup lesson, plus a push/PR GitHub Actions workflow that runs offline tests without secrets. Reworked the README with repository links, Codespaces and local quick starts, prerequisites, costs, module links, checkpoint guidance, and help routes. Added 90-minute instructor notes with timing, common errors, and a skills check; updated the docs site to match.
- **I corrected:** None.
- **Unsure about:** The learner must provide their own API key and configure an account-accessible model for live tasks; automated CI stays offline.

- **Task:** Reduce README and site duplication and add a Labs landing page
- **Codex did:** Added a dedicated documentation-site Labs page with module objectives, durations, lesson links, checkpoint behavior, and API-use notes. Shortened the README to a project landing page with quick start and links to detailed docs; moved course details, repository map, and evaluation results behind the site links. Updated site navigation, home cards, and internal cross-links.
- **I corrected:** None.
- **Unsure about:** GitHub Pages links assume the configured site URL and repository remain `archjayas/support-triage-lab`.

- **Task:** Rewrite the overview as a developer onboarding page
- **Codex did:** Reorganized the overview around the project's purpose, assistant workflow, learner and reference-app paths, API versus offline usage, and repository map. Added clear Get started links near the top and at the end so the page works as an entry point.
- **I corrected:** None.
- **Unsure about:** None.

- **Task:** Simplify the documentation home page
- **Codex did:** Replaced the long landing-page walkthrough with a short description of the project and intended audience, beginner and advanced navigation cards, and a compact See also card section for OpenAI and Codex references. Detailed setup and workflow guidance remains on the linked docs pages.
- **I corrected:** None.
- **Unsure about:** None.
