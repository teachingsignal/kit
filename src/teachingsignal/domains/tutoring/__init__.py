"""Tutoring: does a tutor fit its decisions to the learner in front of it?"""

from .case_template import describe
from .framework import FRAMEWORK
from .questionnaire import SYSTEM_PROMPT, build_prompt, parse_answer
from .reference import DECISION_SETS, reference_cases, reference_decisions, reference_scores

__all__ = [
    "DECISION_SETS",
    "FRAMEWORK",
    "SYSTEM_PROMPT",
    "build_prompt",
    "describe",
    "parse_answer",
    "reference_cases",
    "reference_decisions",
    "reference_scores",
]
