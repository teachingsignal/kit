"""Reference points that give meaning to a raw score."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from .framework import Framework
from .scoring import mean

_TOLERANCE = 1e-9


def random_baseline(
    framework: Framework, conditions: Sequence[Mapping[str, str]]
) -> dict[str, float]:
    """Expected score of each decision if options were picked at random.

    It depends on the cases: two sets of cases have two different baselines.
    """
    return {
        d.name: mean(mean(d.score(o, c) for o in d.options) for c in conditions)
        for d in framework.decisions
    }


def optimum(
    framework: Framework, conditions: Mapping[str, str]
) -> dict[str, tuple[tuple[str, ...], float]]:
    """Return, for each decision, the best-scoring options and their score.

    Several options can tie. Conditions do not change between steps, so
    repeating any one of the returned options at every step reaches the highest
    possible score. That is why the score must not be used as a training target.
    """
    out = {}
    for d in framework.decisions:
        scores = {o: d.score(o, conditions) for o in d.options}
        best = max(scores.values())
        out[d.name] = (tuple(o for o, s in scores.items() if best - s < _TOLERANCE), best)
    return out
