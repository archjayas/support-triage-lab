# Support Triage Lab Friction Log

Use this log to capture moments when setup, documentation, sample data, or the assistant workflow slows a learner down. Keep reports specific so the next change can address the cause.

## Friction entries

Copy this template for each new report:

```text
- Date:
- Learner/task:
- Expected:
- What happened:
- Impact: (blocker, delay, or confusion)
- Environment:
- Resolution/status:
```

### 2026-12-08: Doctor rejects configured API key

- **Learner/task:** Run `make doctor` after setting up `.env`.
- **Expected:** The environment and API reachability checks pass.
- **What happened:** Python and dependencies passed, but the API check returned `AuthenticationError`.
- **Impact:** Blocked before the learner can continue with the API check.
- **Environment:** macOS, Python 3.12, project virtual environment.
- **Resolution/status:** Added specific doctor guidance to verify the API Platform key, remove typos or extra characters, replace a revoked key if needed, and rerun the doctor. The learner still needs to check their local key; its value was not shared or recorded.

### 2026-12-08: Doctor request rejected after key rotation

- **Learner/task:** Run `make doctor` after generating a new API key.
- **Expected:** The API reachability check passes.
- **What happened:** The API returned `BadRequestError` after authentication succeeded.
- **Impact:** Blocked setup despite a valid key.
- **Environment:** macOS, Python 3.12, project virtual environment.
- **Resolution/status:** The doctor requested 8 output tokens, below the Responses API minimum of 16. Increased the request to 16 and made future bad-request details visible without printing credentials.

## OpenAI API documentation

Check the current official documentation before implementing or changing an OpenAI API feature. Record any API behavior that causes friction, the date checked, and the relevant reference in the friction entry or implementation notes.

- [OpenAI API developer docs](https://developers.openai.com/api/docs)
- [Responses API Python reference](https://developers.openai.com/api/reference/python/resources/responses)
- [API error codes and authentication guidance](https://developers.openai.com/api/docs/guides/error-codes)
- [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs.md)
- [File Search tool guide](https://developers.openai.com/api/docs/guides/tools-file-search)

## Codex CLI and `AGENTS.md`

`AGENTS.md` is the repository's durable guidance for Codex. Codex reads project instructions before working and combines applicable instructions from the repository path. Keep this file focused on project requirements, conventions, and workflows.

- [Codex CLI documentation](https://learn.chatgpt.com/docs/codex/cli)
- [Custom instructions with `AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
