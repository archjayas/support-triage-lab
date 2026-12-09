# Glossary

Plain-language definitions for terms used throughout Support Triage Lab.

## Lab and developer terms

**Lab module**  
One section of the hands-on project that teaches a single step, such as setup or classification. Support Triage Lab has five modules in `labs/`.

**Starter code**  
The learner version of the project in `starter/`. It has unfinished parts marked with TODOs for you to complete.

**Reference implementation**  
The completed example code in `app/`. Use it to compare with your work or run a checkpoint against it with `TARGET=app`.

**TODO**  
A marker in code showing a part that still needs to be written or completed. In the starter files, each TODO includes a hint and points to the related lab lesson.

**Checkpoint**  
A quick check for one lab module. For example, `make check-02` checks the classification module in `starter/`. Checkpoints run offline and provide a hint when a TODO remains.

**Source check**  
A check that looks at code files for expected implementation pieces. Support Triage Lab's checkpoints are source checks; they do not run the model or prove every behavior is correct.

**Behavioral test**  
A test that runs code with sample inputs and checks its results. Support Triage Lab's `make test` suite uses saved examples and fake clients to test behavior without making API calls.

**Fixture**  
A saved sample input or result used by tests. Support Triage Lab keeps recorded examples under `tests/fixtures/` so offline tests can reuse them.

**Command-line interface (CLI)**  
A way to run a program by typing a command in a terminal, such as `python -m app.triage --ticket 3`.

**Environment variable**  
A setting supplied to a program when it runs. Support Triage Lab reads `OPENAI_API_KEY` and `OPENAI_MODEL` from the environment or `.env`.

**API key**  
A secret value that lets an application authenticate with an API. Keep `OPENAI_API_KEY` private and out of source code.

**Model**  
An AI system that reads input and generates a response. Support Triage Lab uses the model named by `OPENAI_MODEL`.

## Assistant and support terms

**Nimbus Notes**  
A hypothetical note-taking app used as the sample product in this lab. It does not exist. Its help articles, tickets, and labels are invented for practice.

**Support ticket**  
A message from someone using a product who is stuck and asks the support team for help.

**Triage**  
The first pass over incoming support tickets. It sorts each one by topic and urgency and flags cases that need a person.

**Category**  
The kind of issue a ticket describes, such as billing, syncing, or sharing.

**Priority**  
How quickly a ticket needs attention. In this project, priority is low, medium, or high.

**Label**  
An expected category, priority, or human-review decision assigned to a sample ticket. The labels in `data/golden.json` are the answers used to score predictions.

**Sentiment**  
The tone or emotion expressed in a ticket, such as positive, neutral, or negative.

**Human review**  
A person checks a ticket or draft answer before it is sent. This is useful when the assistant is unsure or the help articles do not cover the request.

## AI and data terms

**Responses API**  
The OpenAI API used by an application to send input to a model and receive a response.

**Structured outputs**  
A way to ask a model for a response that follows a defined data shape, such as fields for category, priority, and sentiment.

**Schema**  
A description of the fields and allowed values a structured response must follow.

**Knowledge base (KB)**  
A collection of help articles the assistant can use to answer support tickets. Support Triage Lab's sample knowledge base is in `data/kb/`.

**Grounded answer**  
An answer based on information found in the knowledge base, rather than a guess.

**Citation**  
A reference that shows which help article supports an answer.

**File Search**  
An OpenAI tool that searches files added to a vector store so the model can find relevant information.

**Vector store**  
A searchable collection of files prepared for semantic search. It lets File Search retrieve relevant text even when a ticket does not use the exact words in an article.

**Golden dataset**  
A set of examples with expected labels. Support Triage Lab's `data/golden.json` is used to measure classification results.

**Keyword baseline**  
A simple classifier that uses word and phrase rules to predict ticket categories, priority, and human review. It makes no AI or API calls and gives a reference score to compare with the assistant.

**Prediction cache**  
A local file that stores completed assistant predictions so later evaluations can reuse them instead of making the same API requests again. Support Triage Lab stores this in the ignored `.eval_cache.json` file.

**Evaluation workflow**  
The process of running the assistant and keyword baseline on the sample tickets, comparing their predictions with the golden labels, and reporting category accuracy, priority accuracy, and needs-human recall. Run it with `make eval`.

**Needs-human recall**  
The share of tickets labeled as needing human review that a classifier correctly flags for review.

**Offline test**  
A test that runs without an API request. Offline tests use local sample data or saved responses, so they do not require a key or incur API usage.
