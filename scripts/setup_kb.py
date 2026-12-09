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
    existing_id = load_vector_store_id(state_path)
    if existing_id:
        print(f"Reusing the saved knowledge base ({existing_id}).")
        return existing_id

    articles = sorted(kb_directory.glob("*.md"))
    if not articles:
        raise FileNotFoundError(f"No Markdown help articles found in {kb_directory}.")

    # Create a client only after checking local state and the article directory.
    client = client or OpenAI()
    vector_store = client.vector_stores.create(name="Support Triage Lab Nimbus Notes help center")

    # Upload each article for File Search, attach it to the store, and wait for
    # indexing. Save the store ID only after every article is ready to search.
    for article_path in articles:
        with article_path.open("rb") as article_file:
            uploaded_file = client.files.create(file=article_file, purpose="assistants")
        indexed_file = client.vector_stores.files.create_and_poll(
            vector_store_id=vector_store.id,
            file_id=uploaded_file.id,
        )
        if indexed_file.status != "completed":
            raise RuntimeError(
                f"Indexing {article_path.name} ended with status {indexed_file.status}."
            )

    save_vector_store_id(vector_store.id, state_path)
    print(f"Uploaded {len(articles)} help articles to the knowledge base.")
    print(f"Saved its ID in {state_path}.")
    return vector_store.id


def main() -> None:
    """Run KB setup from the command line and report failures without secrets."""
    try:
        setup_knowledge_base()
    except Exception as exc:
        print(f"Knowledge base setup failed ({type(exc).__name__}): {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
