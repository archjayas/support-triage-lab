"""Offline schema checks and an opt-in fixture recorder for triage."""

from __future__ import annotations

import json
import os
from pathlib import Path
from types import SimpleNamespace

import pytest

from app import triage
from app.triage import TriageResult

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "tests" / "fixtures" / "triage"
LIVE_TICKET_IDS = ("T-001", "T-012", "T-017")


def test_recorded_fixtures_are_valid_triage_results():
    """Keep offline examples as real schema-valid model outputs."""
    fixtures = sorted(FIXTURE_DIR.glob("*.json"))
    assert len(fixtures) == 3

    for fixture_path in fixtures:
        fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
        assert set(fixture) == {"ticket", "result"}
        assert set(fixture["ticket"]) == {"id", "message"}
        result = TriageResult.model_validate(fixture["result"])
        assert result.model_dump(mode="json") == fixture["result"]


def test_classify_uses_configured_model_and_structured_output(monkeypatch):
    """Prove the function uses the configured model and Pydantic schema."""
    calls = {}
    expected = TriageResult(
        category="sync",
        priority="medium",
        sentiment="neutral",
        needs_human=False,
        reason="The customer needs help syncing notes across devices.",
    )

    def fake_parse(**kwargs):
        """Capture the structured-output request and return a fake result."""
        calls.update(kwargs)
        return SimpleNamespace(output_parsed=expected)

    fake_client = SimpleNamespace(responses=SimpleNamespace(parse=fake_parse))
    monkeypatch.setattr(triage, "OpenAI", lambda: fake_client)
    monkeypatch.setenv("OPENAI_MODEL", "fixture-model")

    result = triage.classify({"id": "T-test", "message": "Notes are not syncing."})

    assert result is expected
    assert calls["model"] == "fixture-model"
    assert calls["text_format"] is TriageResult
    assert "Notes are not syncing." in calls["input"]


@pytest.mark.live
@pytest.mark.skipif(os.getenv("LIVE") != "1", reason="Set LIVE=1 to record live model results.")
def test_record_live_fixtures():
    """Save three live examples so normal tests never need API access."""
    tickets = json.loads((ROOT / "data" / "tickets.json").read_text(encoding="utf-8"))
    by_id = {ticket["id"]: ticket for ticket in tickets}
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)

    for ticket_id in LIVE_TICKET_IDS:
        ticket = by_id[ticket_id]
        result = triage.classify(ticket)
        fixture = {
            "ticket": {"id": ticket["id"], "message": ticket["message"]},
            "result": result.model_dump(mode="json"),
        }
        path = FIXTURE_DIR / f"{ticket_id}.json"
        path.write_text(json.dumps(fixture, indent=2) + "\n", encoding="utf-8")
        print(f"Saved {path.relative_to(ROOT)}")
