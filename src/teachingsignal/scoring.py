"""Scores of the decisions taken in a case.

Every average is unweighted: tables, then decisions, then steps, then cases.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from .framework import AuditError, Framework


def mean(values) -> float:
    values = list(values)
    return sum(values) / len(values)


def score_case(
    framework: Framework,
    steps: Sequence[Mapping[str, str]],
    conditions: Mapping[str, str],
) -> dict[str, float]:
    """Return the average score of each decision across the steps of one case."""
    if not steps:
        raise AuditError("A case needs at least one step.")
    return {
        d.name: mean(d.score(step[d.name], conditions) for step in steps)
        for d in framework.decisions
    }
