"""Keep KB setup idempotent without making live API calls."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from scripts.setup_kb import setup_knowledge_base


class FakeOpenAI:
    """Capture uploads while returning the small pieces setup needs."""

    def __init__(self):
        """Prepare counters and fake API methods for upload assertions."""
        self.vector_store_creations = 0
        self.file_uploads = []
        self.attachments = []
        self.vector_stores = SimpleNamespace(
            create=self.create_vector_store,
            files=SimpleNamespace(create_and_poll=self.attach_file),
        )
        self.files = SimpleNamespace(create=self.upload_file)

    def create_vector_store(self, *, name):
        """Record a vector-store creation and return a stable fake ID."""
        self.vector_store_creations += 1
        assert "Nimbus Notes" in name
        return SimpleNamespace(id="vs_test_store")

    def upload_file(self, *, file, purpose):
        """Record the article filename and upload purpose."""
        self.file_uploads.append((Path(file.name).name, purpose))
        return SimpleNamespace(id=f"file_{len(self.file_uploads)}")

    def attach_file(self, *, vector_store_id, file_id):
        """Record the indexed file attachment and report successful indexing."""
        self.attachments.append((vector_store_id, file_id))
        return SimpleNamespace(status="completed")


def test_setup_uploads_articles_and_reuses_saved_store(tmp_path):
    """Confirm the first setup uploads files and the next run reuses its ID."""
    kb_directory = tmp_path / "kb"
    kb_directory.mkdir()
    (kb_directory / "one.md").write_text("One article", encoding="utf-8")
    (kb_directory / "two.md").write_text("Another article", encoding="utf-8")
    state_path = tmp_path / ".state.json"
    client = FakeOpenAI()

    store_id = setup_knowledge_base(client, kb_directory, state_path)
    reused_id = setup_knowledge_base(client, kb_directory, state_path)

    assert store_id == reused_id == "vs_test_store"
    assert client.vector_store_creations == 1
    assert len(client.file_uploads) == 2
    assert all(purpose == "assistants" for _, purpose in client.file_uploads)
    assert len(client.attachments) == 2
    assert state_path.read_text(encoding="utf-8").find("vs_test_store") >= 0
