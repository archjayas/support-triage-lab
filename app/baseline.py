"""A small keyword-only ticket classifier for comparison with the AI model.

This intentionally uses transparent word lists instead of an API so learners
can see what a simple non-AI baseline gets right and where it misses context.

The word lists were hand-built while reviewing this sample dataset, so the
baseline may be tuned to it. Treat its comparison with the assistant as an
illustrative result, not an independent benchmark.
"""

from __future__ import annotations

import re
from typing import Mapping

from app.triage import Category, Priority, Sentiment, TriageResult

CATEGORY_KEYWORDS: dict[Category, tuple[str, ...]] = {
    Category.SIGN_IN: ("password", "sign in", "login", "reset email", "security key"),
    Category.SYNC: ("sync", "syncing", "devices", "showing on", "pending"),
    Category.BILLING: ("charged", "charge", "billing", "receipt", "refund", "plan", "subscription", "plus"),
    Category.SHARING: ("share", "shared", "sharing", "public", "colleague", "read", "edit"),
    Category.EXPORT: ("export", "download", "zip", "attachments", "switching apps"),
    Category.MOBILE: ("phone", "mobile", "app store", "crash", "crashing", "closes"),
    Category.OFFLINE_MODE: ("offline", "wi-fi", "flight", "reconnect", "upload later"),
    Category.ACCOUNT_DELETION: ("delete my account", "deleting", "erase my account", "permanently", "all my notes"),
}
URGENT_WORDS = ("immediately", "deadline", "in an hour", "urgent", "now", "today")
ANGRY_WORDS = ("unacceptable", "upsetting", "angry", "furious", "terrible", "twice")
MEDIUM_WORDS = ("how do i", "can i", "where", "does", "will", "what should")


def _contains_phrase(text: str, phrase: str) -> bool:
    """Match a keyword as a whole phrase instead of an accidental substring."""
    return re.search(rf"\b{re.escape(phrase)}\b", text) is not None


def classify_baseline(ticket: Mapping[str, object]) -> TriageResult:
    """Classify a ticket with keyword counts and fixed priority rules."""
    message = str(ticket.get("message", "")).strip().lower()
    if not message:
        raise ValueError("The ticket must include a non-empty message.")

    scores = {
        category: sum(_contains_phrase(message, word) for word in words)
        for category, words in CATEGORY_KEYWORDS.items()
    }
    category = max(scores, key=scores.get)
    if scores[category] == 0:
        category = Category.OTHER

    urgent = any(_contains_phrase(message, word) for word in URGENT_WORDS)
    angry = any(_contains_phrase(message, word) for word in ANGRY_WORDS)
    needs_human = urgent or angry or category == Category.OTHER
    priority = Priority.HIGH if urgent or angry else (
        Priority.MEDIUM if any(phrase in message for phrase in MEDIUM_WORDS) else Priority.LOW
    )
    sentiment = Sentiment.NEGATIVE if angry else Sentiment.NEUTRAL
    return TriageResult(
        category=category,
        priority=priority,
        sentiment=sentiment,
        needs_human=needs_human,
        reason="Keyword baseline matched the ticket text to a simple rule.",
    )
