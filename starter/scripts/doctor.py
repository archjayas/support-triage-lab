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
    # TODO 01: Check Python and dependencies, read both required environment
    # variables, and make one small API request only after local checks pass.
    raise NotImplementedError("TODO 01: complete the setup doctor")


if __name__ == "__main__":
    raise SystemExit(main())
