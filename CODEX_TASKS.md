# Codex task prompts: Support Triage Lab

Paste these into Codex one at a time, in order. Wait for each to finish, then run the check under it yourself before moving on. Keep AGENTS.md in the repo root so Codex reads it every time.

## Task 1: Scaffold, data, and doctor

Read AGENTS.md. Scaffold the repo layout it describes, with pyproject.toml (or requirements.txt), Makefile, .gitignore, .env.example, and an empty CODEX_LOG.md. Create data/kb/ with 8 to 10 short Markdown help articles for the fictional Nimbus Notes app (sign-in, sync, billing, sharing, export, mobile, offline mode, account deletion). Create data/tickets.json with 20 realistic synthetic tickets that map to these topics, including 4 tickets the knowledge base cannot answer and 2 angry or urgent ones. Create data/golden.json with the expected category, priority, and needs_human for each ticket. Write scripts/doctor.py and make doctor, which checks Python version, installed packages, both environment variables, and one cheap API call, and prints a plain-language fix for each failure. Add offline tests that validate the data files' shape. Run make test.

**You check:** make setup && make doctor && make test. Read three KB articles and five tickets. Are they realistic? Fix anything that feels off.

## Task 2: Classify tickets with structured outputs

Implement app/triage.py with a classify(ticket) -> TriageResult function. TriageResult is a pydantic model with category (enum from the KB topics plus other), priority (low, medium, high), sentiment (negative, neutral, positive), needs_human (bool), and reason (one sentence). Use the Responses API with structured outputs so the response always matches the schema. Keep the instructions short and readable. Record fixtures for 3 tickets by running live once with LIVE=1, save them under tests/fixtures/, and write offline tests that use them. Add a CLI: python -m app.triage --ticket 3.

**You check:** run the CLI on 3 tickets live. Do you agree with each result? Read triage.py until you can explain every line.

## Task 3: Answer from the knowledge base, with a human gate

Write scripts/setup_kb.py and make kb. It uploads data/kb/ to a vector store once, saves the ID in .state.json, and reuses it on later runs. Implement app/answer.py with answer(ticket, triage) -> Draft, using the Responses API with the file search tool. Draft includes the reply text, the cited KB file names, and a confidence of high or low. Implement app/gate.py. Route a draft to human review when triage says needs_human, when there are no citations, or when confidence is low. In the CLI, show the draft and ask the reviewer to approve, edit, or reject. Add offline tests with fixtures for one answerable ticket and one ticket the KB cannot answer.

**You check:** make kb, then run the full flow on an answerable ticket and an unanswerable one. The unanswerable one must go to human review, not get a made-up answer.

## Task 4: Evaluate against a golden set and a baseline

Write app/baseline.py, a simple keyword classifier with no AI. Write scripts/run_eval.py and make eval. It runs both the baseline and the assistant on all 20 tickets, compares them with data/golden.json, and prints a table: category accuracy, priority accuracy, and needs_human recall (how many tickets that needed a human were caught). Save results to eval_results.json. Cache live results so reruns are free. Add offline tests for the scoring math.

**You check:** make eval. Does the assistant beat the baseline on every metric? If not, improve the instructions in triage.py and rerun. Write the before and after numbers in CODEX_LOG.md. This is your teaching story.

## Task 5: Turn it into a lab

Create labs/01-setup.md through labs/05-evaluate.md: (1) set up and run doctor, (2) classify with structured outputs, (3) answer with file search, (4) add the human gate, (5) evaluate against a baseline. Each module has: a learning objective, why it matters, numbered steps, a "check your work" command (make check-0N), and a troubleshooting section with the two most likely errors. Create starter/ from app/, replacing the key logic in each module with clear TODO comments and hints. Write checkpoint tests so make check-0N passes against app/ and fails with a helpful message against an unfinished starter/.

**You check:** run make check-02 on starter/ (should fail with a clear hint) and with TARGET=app (should pass).

## Task 6: Make setup reliable and publish-ready

Add .devcontainer/devcontainer.json so the repo opens in GitHub Codespaces with Python and dependencies ready and make doctor as the first suggested step. Add a GitHub Actions workflow that runs make test on every push and pull request (offline, no secrets). Write README.md as the lab landing page: what you will build, time needed (about 90 minutes), prerequisites, cost note, quick start, module list, and how to get help. Add TEACHING_NOTES.md with a session plan for a 90-minute live workshop, common learner errors, and a short skills check learners complete at the end.

**You check:** open the repo in a fresh Codespace and complete Module 1 as if you were a learner. Time it. Fix every place you got stuck.
