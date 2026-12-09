"""Upload the Nimbus Notes help articles for File Search.

``make kb`` creates a vector store, uploads each Markdown article, waits until
indexing completes, and saves the store ID in ``.state.json``. Later runs read
that ID and reuse the existing store instead of creating duplicate resources.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.state import ROOT, STATE_PATH, load_vector_store_id, save_vector_store_id

load_dotenv()
KB_DIRECTORY = ROOT / "data" / "kb"


def setup_knowledge_base(
    client: OpenAI | None = None,
    kb_directory: Path = KB_DIRECTORY,
    state_path: Path = STATE_PATH,
) -> str:
    """Create and populate a vector store once, then return its saved ID.

    Optional arguments make the upload behavior testable with a fake client and
    temporary files without making network requests.
    """
    # TODO 03: Reuse saved state or upload each Markdown article and wait for
    # indexing before saving the new vector-store ID.
    raise NotImplementedError("TODO 03: set up the File Search knowledge base")


def main() -> None:
    """Run KB setup from the command line and report failures without secrets."""
    try:
        setup_knowledge_base()
    except Exception as exc:
        print(f"Knowledge base setup failed ({type(exc).__name__}): {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
