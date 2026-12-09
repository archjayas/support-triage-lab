"""A small keyword-only ticket classifier for comparison with the AI model.

This intentionally uses transparent word lists instead of an API so learners
can see what a simple non-AI baseline gets right and where it misses context.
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
    # TODO 05: Count category keyword matches, then apply urgency and review
    # rules without creating an OpenAI client. See labs/05-evaluate.md.
    raise NotImplementedError("TODO 05: implement the keyword-only baseline")
