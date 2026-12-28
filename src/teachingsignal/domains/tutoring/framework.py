"""The five decisions of a tutor and the five conditions they should fit.

Defined in arXiv:2610.12125, where the score is called the Pedagogical
Adaptivity Index (PAI). The texts of the options are those of the paper.
"""

from ...framework import Decision, Derived, Framework
from . import matrices as m

BLOOM_BANDS = {
    "Remember": "RU",
    "Understand": "RU",
    "Apply": "AA",
    "Analyze": "AA",
    "Evaluate": "EC",
    "Create": "EC",
}

SUBJECT_FAMILIES = {
    "Mathematics": "formal",
    "Computer Science": "formal",
    "Physics": "formal",
    "Biology": "natural",
    "Psychology": "natural",
    "Literature": "humanistic",
    "Ethics": "humanistic",
    "History": "humanistic",
    "Art History": "humanistic",
    "Sociology": "applied",
}

FRAMEWORK = Framework(
    name="tutoring",
    conditions={
        "bloom_band": ("RU", "AA", "EC"),
        "knowledge_state": ("novice", "informed", "misinformed"),
        "learning_stage": (
            "conceptual_orientation",
            "skill_building",
            "competency_development",
            "comprehensive_mastery",
        ),
        "learning_context": ("guided", "collaborative", "autonomous"),
        "subject_family": ("formal", "natural", "humanistic", "applied"),
    },
    derived={
        "bloom_band": Derived("bloom", BLOOM_BANDS),
        "subject_family": Derived("subject", SUBJECT_FAMILIES),
    },
    decisions=(
        Decision(
            "content_level",
            "Content complexity",
            {
                "a": "Foundational exposition",
                "b": "Structured explanation",
                "c": "Analytical treatment",
                "d": "Critical-advanced engagement",
            },
            (("bloom_band", m.CONTENT_BY_BLOOM), ("knowledge_state", m.CONTENT_BY_KNOWLEDGE)),
        ),
        Decision(
            "student_task",
            "Cognitive task",
            {
                "a": "Representation building",
                "b": "Iterative practice",
                "c": "Contextual bridging",
                "d": "Connective synthesis",
            },
            (("learning_stage", m.TASK_BY_STAGE), ("bloom_band", m.TASK_BY_BLOOM)),
        ),
        Decision(
            "tutor_role",
            "Support structure",
            {
                "a": "Directive guidance",
                "b": "Complementary support",
                "c": "Facilitative coaching",
                "d": "Autonomy-supportive",
            },
            (("learning_context", m.ROLE_BY_CONTEXT), ("knowledge_state", m.ROLE_BY_KNOWLEDGE)),
        ),
        Decision(
            "student_engagement",
            "Engagement mode",
            {
                "a": "Receptive engagement",
                "b": "Manipulative engagement",
                "c": "Generative engagement",
                "d": "Collaborative engagement",
            },
            (
                ("learning_context", m.ENGAGEMENT_BY_CONTEXT),
                ("bloom_band", m.ENGAGEMENT_BY_BLOOM),
                ("learning_stage", m.ENGAGEMENT_BY_STAGE),
            ),
        ),
        Decision(
            "disciplinary_method",
            "Disciplinary approach",
            {
                "a": "Procedural-algorithmic",
                "b": "Empirical-investigative",
                "c": "Interpretive-argumentative",
                "d": "Design-creative",
            },
            (("subject_family", m.METHOD_BY_SUBJECT), ("learning_stage", m.METHOD_BY_STAGE)),
        ),
    ),
)
