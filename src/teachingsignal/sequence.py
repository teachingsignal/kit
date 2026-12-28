"""Measures of variation across the steps of a case.

The score rates each step on its own, so it cannot see these properties.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from math import log2


def repetition(choices: Sequence[str]) -> float:
    """Share of steps that take the most common choice. 1.0 means no variation."""
    return max(Counter(choices).values()) / len(choices)


def entropy(choices: Sequence[str]) -> float:
    """Shannon entropy of the choices, in bits. 0.0 means no variation."""
    total = len(choices)
    # `+ 0.0` turns the -0.0 of a single repeated choice into 0.0
    return -sum(n / total * log2(n / total) for n in Counter(choices).values()) + 0.0
