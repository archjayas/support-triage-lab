"""Read and write IDs for remote resources used by local lab commands.

The root ``.state.json`` file stores the vector-store ID created by ``make kb``.
It contains no API credentials and lets the answer command find the same store
without uploading the help articles again.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".state.json"


def load_vector_store_id(state_path: Path = STATE_PATH) -> str | None:
    """Return the saved ID, or None when knowledge-base setup has not run.

    A malformed state file is an error instead of silently creating another
    remote store, which could leave duplicate copies of the help articles.
    """
    if not state_path.exists():
        return None

    state = json.loads(state_path.read_text(encoding="utf-8"))
    vector_store_id = state.get("vector_store_id")
    if not isinstance(vector_store_id, str) or not vector_store_id:
        raise ValueError(f"{state_path} does not contain a valid vector_store_id.")
    return vector_store_id


def save_vector_store_id(vector_store_id: str, state_path: Path = STATE_PATH) -> None:
    """Save the ID after the articles finish indexing so later runs can reuse it."""
    state_path.write_text(
        json.dumps({"vector_store_id": vector_store_id}, indent=2) + "\n",
        encoding="utf-8",
    )
