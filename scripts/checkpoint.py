"""Run a focused source checkpoint for a lab module.

The checkpoints accept ``TARGET=starter`` or ``TARGET=app`` and give a short,
module-specific hint when a starter TODO remains. They inspect implementation
source without API calls so learners can run them offline.
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CHECKS = {
    1: {
        "files": ("scripts/doctor.py",),
        "signals": ("OPENAI_API_KEY", "OPENAI_MODEL", "responses.create"),
        "hint": "Complete main() in scripts/doctor.py: check local setup first, then make one small Responses API call.",
    },
    2: {
        "files": ("app/triage.py",),
        "signals": ("class TriageResult", "responses.parse", "text_format=TriageResult"),
        "hint": "Complete classify() in app/triage.py with responses.parse and the TriageResult schema.",
    },
    3: {
        "files": ("scripts/setup_kb.py", "app/answer.py"),
        "signals": ("create_and_poll", '"type": "file_search"', "file_citation"),
        "hint": "Finish KB upload/indexing in scripts/setup_kb.py and grounded drafting/citations in app/answer.py.",
    },
    4: {
        "files": ("app/gate.py", "app/answer.py"),
        "signals": ("triage.needs_human", "draft.cited_files", "Confidence.LOW", '"approve"', '"edit"', '"reject"'),
        "hint": "Implement all three review conditions in app/gate.py and preserve approve/edit/reject in the answer CLI.",
    },
    5: {
        "files": ("app/baseline.py", "scripts/run_eval.py"),
        "signals": ("def classify_baseline", "def score_predictions", "category_accuracy", "priority_accuracy", "needs_human_recall", "CACHE_PATH"),
        "hint": "Implement the keyword rules and evaluation scoring/cache in app/baseline.py and scripts/run_eval.py.",
    },
}


def check_checkpoint(module: int, target: str) -> tuple[bool, str]:
    """Check required source files and implementation signals for one module."""
    if module not in CHECKS:
        return False, "Choose a checkpoint number from 1 through 5."
    if target not in {"starter", "app"}:
        return False, "TARGET must be starter or app, for example: make check-02 TARGET=app."

    spec = CHECKS[module]
    sources: list[str] = []
    missing_files = []
    for relative_path in spec["files"]:
        path = ROOT / (f"{target}/" if relative_path.startswith(("app/", "scripts/")) and target == "starter" else "") / relative_path
        if not path.is_file():
            missing_files.append(relative_path)
        else:
            sources.append(path.read_text(encoding="utf-8"))
    if missing_files:
        return False, f"Missing {', '.join(missing_files)}. Start with labs/{module:02d}-*.md."

    combined = "\n".join(sources)
    if target == "starter" and f"TODO {module:02d}:" in combined:
        return False, f"Checkpoint {module:02d} is not complete yet. {spec['hint']}"

    absent = [signal for signal in spec["signals"] if signal not in combined]
    if absent:
        return False, f"Checkpoint {module:02d} is missing {', '.join(absent)}. {spec['hint']}"
    return True, f"Checkpoint {module:02d} passed for TARGET={target}."


def main() -> int:
    """Parse the requested checkpoint and return a status suitable for make."""
    parser = argparse.ArgumentParser(description="Check a Support Triage Lab lab module.")
    parser.add_argument("module", type=int, choices=range(1, 6))
    parser.add_argument("--target", default="starter", choices=("starter", "app"))
    args = parser.parse_args()

    passed, message = check_checkpoint(args.module, args.target)
    print(("PASS: " if passed else "FAIL: ") + message)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
