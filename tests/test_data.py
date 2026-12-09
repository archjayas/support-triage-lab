"""Keep the synthetic lab data consistent and easy to load."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "sign_in", "sync", "billing", "sharing", "export", "mobile",
    "offline_mode", "account_deletion", "other",
}
PRIORITIES = {"low", "medium", "high"}


def load_json(path: Path):
    """Load a repository JSON fixture for shape checks."""
    return json.loads(path.read_text(encoding="utf-8"))


def test_ticket_data_has_twenty_unique_well_formed_tickets():
    """Check all synthetic tickets have the expected fields and unique IDs."""
    tickets = load_json(ROOT / "data/tickets.json")
    assert len(tickets) == 20
    assert len({ticket["id"] for ticket in tickets}) == 20
    for ticket in tickets:
        assert set(ticket) == {"id", "message", "topic", "kb_answerable"}
        assert ticket["id"].startswith("T-")
        assert ticket["message"].strip()
        assert ticket["topic"] in CATEGORIES
        assert isinstance(ticket["kb_answerable"], bool)


def test_golden_data_matches_tickets_and_has_valid_labels():
    """Check every ticket has one golden row with labels in the supported sets."""
    tickets = load_json(ROOT / "data/tickets.json")
    golden = load_json(ROOT / "data/golden.json")
    assert len(golden) == len(tickets)
    assert {row["ticket_id"] for row in golden} == {row["id"] for row in tickets}
    for row in golden:
        assert set(row) == {"ticket_id", "category", "priority", "needs_human"}
        assert row["category"] in CATEGORIES
        assert row["priority"] in PRIORITIES
        assert isinstance(row["needs_human"], bool)


def test_knowledge_base_covers_topics_and_has_eight_to_ten_articles():
    """Keep the sample help center within the requested size and topic coverage."""
    articles = sorted((ROOT / "data/kb").glob("*.md"))
    assert 8 <= len(articles) <= 10
    content = "\n".join(article.read_text(encoding="utf-8").lower() for article in articles)
    for phrase in ("signing in", "sync", "billing", "sharing", "export", "mobile", "offline", "deleting your account"):
        assert phrase in content


def test_four_tickets_are_outside_the_knowledge_base_and_escalated():
    """Confirm unsupported tickets are clearly identified and need human review."""
    tickets = {row["id"]: row for row in load_json(ROOT / "data/tickets.json")}
    golden = {row["ticket_id"]: row for row in load_json(ROOT / "data/golden.json")}
    unsupported = {ticket_id for ticket_id, ticket in tickets.items() if not ticket["kb_answerable"]}
    assert unsupported == {"T-017", "T-018", "T-019", "T-020"}
    assert all(golden[ticket_id]["needs_human"] for ticket_id in unsupported)
