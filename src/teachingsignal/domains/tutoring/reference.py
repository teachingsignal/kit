"""Reference cases and decisions released with arXiv:2610.12125.

Only conditions, option letters and scores. No narratives and no text written
by any model.
"""

from __future__ import annotations

import csv
from importlib.resources import files

DECISION_SETS = {
    "audited_model": "Gemini 3.1 Pro Preview, 2,000 cases",
    "open_model_before": "Qwen3-32B before fine-tuning, 199 new cases",
    "open_model_after": "Qwen3-32B fine-tuned to maximize the score, 200 new cases",
}


def _load(name: str) -> list[dict[str, str]]:
    path = files(__package__) / "data" / f"{name}.csv"
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def reference_cases() -> list[dict[str, str]]:
    """Return the conditions of the 2,000 cases."""
    return _load("cases")


def reference_decisions(name: str = "audited_model") -> list[dict[str, str]]:
    """Return the letters chosen by one of the models in ``DECISION_SETS``."""
    if name not in DECISION_SETS:
        raise ValueError(f"{name!r} is not available. Use one of: {', '.join(DECISION_SETS)}.")
    return _load(f"decisions_{name}")


def reference_scores() -> list[dict[str, str]]:
    """Return the published scores of the audited model, one row per case."""
    return _load("scores_audited_model")
