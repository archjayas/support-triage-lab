# Configure your environment

The environment doctor reads `OPENAI_API_KEY` and `OPENAI_MODEL`. For local work, keep both values in an ignored `.env` file.

1. Install dependencies with `make setup`.
2. Copy `.env.example` to `.env`.
3. Replace the example values with your API key and an available model name.
4. Run `make doctor` to check the setup and API connection.

The doctor never prints the key. If you use a managed development environment, store the key as a secret instead of adding it to a checked-in file.
