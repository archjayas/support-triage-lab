"""Evaluate model triage against the keyword baseline and expected labels.

The runner reads tickets from ``data/tickets.json`` and expected labels from
``data/golden.json``. It classifies each ticket with the configured model,
reusing compatible predictions from the ignored ``.eval_cache.json`` file,
then compares those predictions and the keyword baseline with the golden set.
The score summary is printed and saved to ``eval_results.json``. A first run
can make up to 20 API calls; cached reruns avoid calls for unchanged inputs.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Mapping, Sequence

from app.baseline import classify_baseline
from app.triage import INSTRUCTIONS, TriageResult, classify

ROOT = Path(__file__).resolve().parents[1]
TICKETS_PATH = ROOT / "data" / "tickets.json"
GOLDEN_PATH = ROOT / "data" / "golden.json"
CACHE_PATH = ROOT / ".eval_cache.json"
RESULTS_PATH = ROOT / "eval_results.json"


def score_predictions(
    predictions: Mapping[str, Mapping[str, Any]],
    golden: Sequence[Mapping[str, Any]],
) -> dict[str, float]:
    """Compute the three evaluation metrics as fractions from 0 to 1.

    Category and priority accuracy count exact matches across all golden rows.
    Needs-human recall only uses rows whose expected ``needs_human`` is true:
    caught expected-review tickets divided by all expected-review tickets.
    Missing predictions and empty golden sets are errors so partial data cannot
    silently produce misleading scores.
    """
    if not golden:
        raise ValueError("The golden set must contain at least one ticket.")
    expected_ids = {str(row["ticket_id"]) for row in golden}
    if expected_ids - predictions.keys():
        missing = ", ".join(sorted(expected_ids - predictions.keys()))
        raise ValueError(f"Missing predictions for: {missing}")

    category_correct = priority_correct = human_caught = human_expected = 0
    for expected in golden:
        actual = predictions[str(expected["ticket_id"])]
        category_correct += actual["category"] == expected["category"]
        priority_correct += actual["priority"] == expected["priority"]
        if expected["needs_human"]:
            human_expected += 1
            human_caught += actual["needs_human"] is True

    return {
        "category_accuracy": category_correct / len(golden),
        "priority_accuracy": priority_correct / len(golden),
        "needs_human_recall": human_caught / human_expected if human_expected else 1.0,
    }


def _load_json(path: Path) -> Any:
    """Read a UTF-8 JSON file, such as the ticket set or golden labels."""
    return json.loads(path.read_text(encoding="utf-8"))


def _cache_key(ticket: Mapping[str, Any], model: str) -> str:
    """Fingerprint inputs that can change a model prediction.

    Including ticket contents, configured model, and instruction text prevents
    reuse when the sample or prompt changes. The digest itself contains no
    ticket text or secret values.
    """
    payload = json.dumps(
        {"ticket": ticket, "model": model, "instructions": INSTRUCTIONS},
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _load_cache() -> dict[str, Any]:
    """Load the local prediction cache, or start empty on the first run."""
    if not CACHE_PATH.exists():
        return {}
    return _load_json(CACHE_PATH)


def _save_json(path: Path, value: Any) -> None:
    """Write formatted UTF-8 JSON so generated results stay easy to inspect."""
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def _as_prediction(result: TriageResult) -> dict[str, Any]:
    """Keep category, priority, and review flag; ignore sentiment and reason."""
    data = result.model_dump(mode="json")
    return {field: data[field] for field in ("category", "priority", "needs_human")}


def evaluate() -> dict[str, Any]:
    """Score the assistant and keyword baseline against the complete golden set.

    Each successful model response is cached immediately. If a later request
    fails, the next run can reuse earlier completed tickets instead of paying
    for them again. The baseline runs locally and is recomputed each time.
    """
    tickets = _load_json(TICKETS_PATH)
    golden = _load_json(GOLDEN_PATH)
    model = os.getenv("OPENAI_MODEL")
    if not model:
        raise RuntimeError("Set OPENAI_MODEL in .env before running make eval.")

    cache = _load_cache()
    assistant_predictions: dict[str, dict[str, Any]] = {}
    # Complete model calls one ticket at a time and persist each result so an
    # interrupted evaluation can resume without repeating finished requests.
    for ticket in tickets:
        ticket_id = str(ticket["id"])
        key = _cache_key(ticket, model)
        entry = cache.get(ticket_id, {})
        if entry.get("key") == key and "prediction" in entry:
            prediction = entry["prediction"]
            print(f"Using cached triage for {ticket_id}.")
        else:
            prediction = _as_prediction(classify(ticket))
            cache[ticket_id] = {"key": key, "prediction": prediction}
            _save_json(CACHE_PATH, cache)
            print(f"Classified {ticket_id}.")
        assistant_predictions[ticket_id] = prediction

    # The baseline is deterministic and does not use the OpenAI API.
    baseline_predictions = {
        str(ticket["id"]): _as_prediction(classify_baseline(ticket)) for ticket in tickets
    }
    # Store metric definitions next to the numbers for a self-describing file.
    results = {
        "ticket_count": len(tickets),
        "metrics": {
            "category_accuracy": "Exact-match category predictions divided by ticket count.",
            "priority_accuracy": "Exact-match priority predictions divided by ticket count.",
            "needs_human_recall": "Human-review tickets caught divided by tickets that need review.",
        },
        "baseline": score_predictions(baseline_predictions, golden),
        "assistant": score_predictions(assistant_predictions, golden),
    }
    _save_json(RESULTS_PATH, results)
    _print_table(results)
    print(f"Saved results to {RESULTS_PATH.relative_to(ROOT)}.")
    print(f"Cached model predictions in {CACHE_PATH.relative_to(ROOT)}.")
    return results


def _print_table(results: Mapping[str, Any]) -> None:
    """Print metric fractions as readable percentages for both classifiers."""
    print("\nEvaluation on the golden set")
    print(f"{'Metric':<24} {'Baseline':>12} {'Assistant':>12}")
    print("-" * 50)
    labels = (
        ("category_accuracy", "Category accuracy"),
        ("priority_accuracy", "Priority accuracy"),
        ("needs_human_recall", "Needs-human recall"),
    )
    for key, label in labels:
        baseline = results["baseline"][key] * 100
        assistant = results["assistant"][key] * 100
        print(f"{label:<24} {baseline:>11.1f}% {assistant:>11.1f}%")


def main() -> None:
    """Run evaluation as a script and show a concise error if setup/API fails."""
    try:
        evaluate()
    except Exception as exc:
        raise SystemExit(f"Evaluation failed ({type(exc).__name__}): {exc}") from exc


if __name__ == "__main__":
    main()
