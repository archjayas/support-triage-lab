"""Check local setup and confirm that a small Responses API request can succeed.

The doctor checks local requirements first, so learners can fix Python, package,
or environment problems before it tries to contact the API. It never prints the
API key.
"""

from __future__ import annotations

import importlib.metadata
import os
import sys


def main() -> int:
    """Run setup checks in order and return a failing status when one fails."""
    failed = False

    # Load local settings from .env when python-dotenv is installed. If it is
    # missing, continue so the package check below can explain how to install it.
    try:
        from dotenv import load_dotenv
    except ImportError:
        load_dotenv = None
    if load_dotenv:
        load_dotenv()

    # Check the interpreter before doing any work that depends on Python 3.11+.
    if sys.version_info < (3, 11):
        print("FAIL: Python 3.11 or newer is required. Install Python 3.11+ and rerun make doctor.")
        failed = True
    else:
        print(f"OK: Python {sys.version_info.major}.{sys.version_info.minor}")

    # Check both package metadata and imports, which catches incomplete installs.
    required_packages = {"openai": "openai", "pydantic": "pydantic", "python-dotenv": "dotenv"}
    for package, module in required_packages.items():
        try:
            importlib.metadata.version(package)
            __import__(module)
        except (importlib.metadata.PackageNotFoundError, ImportError):
            print(f"FAIL: {package} is missing. Run make setup to install the lab dependencies.")
            failed = True
        else:
            print(f"OK: {package} is installed")

    # Read settings without displaying their values. The key is always secret.
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL")
    if not api_key:
        print("FAIL: OPENAI_API_KEY is not set. Copy .env.example to .env and add your API key.")
        failed = True
    if not model:
        print("FAIL: OPENAI_MODEL is not set. Copy .env.example to .env and set a model name.")
        failed = True

    # Avoid a network request until every local requirement is in place.
    if failed:
        print("Fix the items above, then run make doctor again.")
        return 1

    # This is the doctor's only API call. A short timeout and disabled retries
    # keep the check quick. The API requires max_output_tokens to be at least 16.
    try:
        from openai import AuthenticationError, BadRequestError, OpenAI

        client = OpenAI(api_key=api_key, timeout=15.0, max_retries=0)
        client.responses.create(model=model, input="Reply with OK.", max_output_tokens=16)
    # Give the most common API failures a direct fix without exposing secrets.
    except AuthenticationError:
        print("FAIL: OpenAI rejected the API key (AuthenticationError).")
        print("Check that OPENAI_API_KEY in .env is an active API key from the OpenAI API Platform.")
        print("Remove any placeholder, typo, or extra characters. If needed, create a new API key, update .env, and rerun make doctor.")
        return 1
    except BadRequestError as exc:
        print("FAIL: OpenAI rejected the doctor request (BadRequestError).")
        if exc.message:
            print(f"API detail: {exc.message}")
        print("Check OPENAI_MODEL and the request details above, then rerun make doctor.")
        return 1
    except Exception as exc:  # The SDK has several API and connection exception types.
        print(f"FAIL: The API check could not complete ({type(exc).__name__}).")
        print("Check your key, model access, account limits, and network connection, then rerun make doctor.")
        return 1

    print("OK: OpenAI Responses API is reachable")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
