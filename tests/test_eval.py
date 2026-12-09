"""Offline checks for evaluation metrics and missing predictions."""

import pytest

from scripts.run_eval import score_predictions


def test_score_predictions_calculates_accuracy_and_human_recall():
    """Score exact labels and recall only across golden human-review cases."""
    predictions = {
        "T-1": {"category": "billing", "priority": "high", "needs_human": True},
        "T-2": {"category": "sync", "priority": "low", "needs_human": True},
        "T-3": {"category": "other", "priority": "medium", "needs_human": False},
    }
    golden = [
        {"ticket_id": "T-1", "category": "billing", "priority": "high", "needs_human": True},
        {"ticket_id": "T-2", "category": "sync", "priority": "medium", "needs_human": True},
        {"ticket_id": "T-3", "category": "other", "priority": "medium", "needs_human": False},
    ]

    assert score_predictions(predictions, golden) == {
        "category_accuracy": 1.0,
        "priority_accuracy": 2 / 3,
        "needs_human_recall": 1.0,
    }


def test_score_predictions_requires_predictions_for_every_golden_ticket():
    """Avoid silently scoring a partial set as if it were complete."""
    with pytest.raises(ValueError, match="Missing predictions for: T-1"):
        score_predictions({}, [{"ticket_id": "T-1"}])


def test_score_predictions_rejects_empty_golden_set():
    """Metrics need a non-empty evaluation set to be meaningful."""
    with pytest.raises(ValueError, match="at least one ticket"):
        score_predictions({}, [])
