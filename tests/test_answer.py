"""Offline answer drafting and human-gate tests using recorded responses."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from app import answer as answer_module
from app.answer import Confidence, Draft
from app.gate import review_reasons, should_route_to_human
from app.triage import TriageResult

ROOT = Path(__file__).resolve().parents[1]
ANSWER_FIXTURES = ROOT / "tests" / "fixtures" / "answer"


def load_fixtures():
    """Load both the supported and unsupported answer examples."""
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(ANSWER_FIXTURES.glob("*.json"))
    ]


def fake_response(output_text: str, cited_files: list[str]):
    """Shape a lightweight Responses API object from a saved fixture."""
    annotations = [
        SimpleNamespace(type="file_citation", filename=filename)
        for filename in cited_files
    ]
    content = SimpleNamespace(type="output_text", annotations=annotations)
    message = SimpleNamespace(type="message", content=[content])
    return SimpleNamespace(output_text=output_text, output=[message])


@pytest.mark.parametrize("fixture", load_fixtures(), ids=["answerable", "unsupported"])
def test_answer_uses_file_search_and_saved_response(fixture, monkeypatch):
    """Use saved API results to check reply text and extracted citations."""
    recorded = fixture["response"]
    api_response = fake_response(recorded["output_text"], recorded["cited_files"])
    calls = {}

    def fake_create(**kwargs):
        """Capture the request and return its saved API response."""
        calls.update(kwargs)
        return api_response

    fake_client = SimpleNamespace(responses=SimpleNamespace(create=fake_create))
    monkeypatch.setattr(answer_module, "OpenAI", lambda: fake_client)
    monkeypatch.setattr(answer_module, "load_vector_store_id", lambda: "vs_fixture")
    monkeypatch.setenv("OPENAI_MODEL", "fixture-model")

    draft = answer_module.answer(
        fixture["ticket"], TriageResult.model_validate(fixture["triage"])
    )

    assert draft.reply == recorded["output_text"]
    assert draft.cited_files == recorded["cited_files"]
    expected_confidence = Confidence.HIGH if recorded["cited_files"] else Confidence.LOW
    assert draft.confidence == expected_confidence
    assert calls["model"] == "fixture-model"
    assert calls["tools"] == [
        {"type": "file_search", "vector_store_ids": ["vs_fixture"]}
    ]


def test_gate_routes_unsupported_fixture_to_a_human():
    """Check all three review reasons for a ticket the KB cannot answer."""
    fixture = next(item for item in load_fixtures() if item["ticket"]["id"] == "T-020")
    triage = TriageResult.model_validate(fixture["triage"])
    draft = Draft(
        reply=fixture["response"]["output_text"],
        cited_files=fixture["response"]["cited_files"],
        confidence="low",
    )

    assert should_route_to_human(triage, draft)
    assert "triage requested human review" in review_reasons(triage, draft)
    assert "no help-center sources were cited" in review_reasons(triage, draft)
    assert "draft confidence is low" in review_reasons(triage, draft)


def test_gate_allows_a_cited_high_confidence_answer():
    """A supported, cited draft with no triage flag passes the gate."""
    fixture = next(item for item in load_fixtures() if item["ticket"]["id"] == "T-001")
    triage = TriageResult.model_validate(fixture["triage"])
    draft = Draft(
        reply=fixture["response"]["output_text"],
        cited_files=fixture["response"]["cited_files"],
        confidence="high",
    )

    assert not should_route_to_human(triage, draft)
    assert review_reasons(triage, draft) == []


@pytest.mark.parametrize(
    ("actions", "expected"),
    [
        (["approve"], "Draft approved for sending."),
        (["edit", "Updated reply."], "Updated reply."),
        (["reject"], "Draft rejected. Do not send it."),
    ],
)
def test_review_cli_supports_approve_edit_and_reject(actions, expected, capsys):
    """Keep all reviewer choices available without a terminal/API session."""
    replies = iter(actions)
    answer_module._review_draft(lambda _prompt: next(replies))
    assert expected in capsys.readouterr().out
