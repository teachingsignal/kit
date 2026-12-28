"""Teaching Signal: an open audit kit for decisions that should fit their conditions."""

from .audit import Report, audit, load_domain
from .baselines import optimum, random_baseline
from .framework import AuditError, Decision, Derived, Framework
from .sequence import entropy, repetition

__version__ = "0.1.0.dev0"

__all__ = [
    "AuditError",
    "Decision",
    "Derived",
    "Framework",
    "Report",
    "audit",
    "entropy",
    "load_domain",
    "optimum",
    "random_baseline",
    "repetition",
]
