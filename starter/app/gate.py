"""Route risky or unsupported reply drafts to a human reviewer.

The gate is intentionally small and inspectable. It combines the triage flag
with evidence checks so an unsupported draft is not sent automatically.
"""

from __future__ import annotations

from app.answer import Confidence, Draft
from app.triage import TriageResult


def review_reasons(triage: TriageResult, draft: Draft) -> list[str]:
    """List every independent reason a person should review the draft.

    Human review is required when triage requested it, the draft has no source
    citations, or its confidence is low.
    """
    # TODO 04: Return a reason when triage requests review, citations are
    # missing, or draft confidence is low. See labs/04-human-gate.md.
    raise NotImplementedError("TODO 04: implement the human-review gate")


def should_route_to_human(triage: TriageResult, draft: Draft) -> bool:
    """Return whether ``review_reasons`` found at least one gate condition."""
    return bool(review_reasons(triage, draft))
