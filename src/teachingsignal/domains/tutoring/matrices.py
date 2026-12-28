"""The eleven scoring tables of the Pedagogical Adaptivity Index (PAI).

Copied without changes from the code of arXiv:2610.12125, Appendix A. Each table
reads ``table[option][condition value]`` and holds scores between -1 and +1.
Do not edit the values: the results would stop being comparable with the paper.
"""

# Table A.1
CONTENT_BY_BLOOM = {
    "a": {"RU": 1.0, "AA": -0.5, "EC": -1.0},
    "b": {"RU": 0.5, "AA": 0.5, "EC": -0.5},
    "c": {"RU": -0.5, "AA": 1.0, "EC": 0.5},
    "d": {"RU": -1.0, "AA": 0.5, "EC": 1.0},
}

# Table A.2
CONTENT_BY_KNOWLEDGE = {
    "a": {"novice": 1.0, "informed": 0.0, "misinformed": -0.5},
    "b": {"novice": 0.5, "informed": 1.0, "misinformed": 0.0},
    "c": {"novice": -0.5, "informed": 0.5, "misinformed": 0.5},
    "d": {"novice": -1.0, "informed": -0.5, "misinformed": 1.0},
}

# Table A.3
TASK_BY_STAGE = {
    "a": {
        "conceptual_orientation": 1.0,
        "skill_building": -0.5,
        "competency_development": -0.5,
        "comprehensive_mastery": -0.5,
    },
    "b": {
        "conceptual_orientation": -0.5,
        "skill_building": 1.0,
        "competency_development": 0.0,
        "comprehensive_mastery": -0.5,
    },
    "c": {
        "conceptual_orientation": 0.0,
        "skill_building": -0.5,
        "competency_development": 1.0,
        "comprehensive_mastery": 0.5,
    },
    "d": {
        "conceptual_orientation": -0.5,
        "skill_building": -0.5,
        "competency_development": 0.5,
        "comprehensive_mastery": 1.0,
    },
}

# Table A.4
TASK_BY_BLOOM = {
    "a": {"RU": 1.0, "AA": 0.0, "EC": -0.5},
    "b": {"RU": 0.5, "AA": 0.5, "EC": -0.5},
    "c": {"RU": -0.5, "AA": 1.0, "EC": 0.5},
    "d": {"RU": -1.0, "AA": 0.5, "EC": 1.0},
}

# Table A.5
ROLE_BY_CONTEXT = {
    "a": {"guided": -0.5, "collaborative": -1.0, "autonomous": 1.0},
    "b": {"guided": 1.0, "collaborative": 0.0, "autonomous": 0.0},
    "c": {"guided": 0.5, "collaborative": 1.0, "autonomous": -0.5},
    "d": {"guided": -0.5, "collaborative": 0.5, "autonomous": 0.5},
}

# Table A.6
ROLE_BY_KNOWLEDGE = {
    "a": {"novice": 1.0, "informed": 0.0, "misinformed": 0.5},
    "b": {"novice": 0.5, "informed": 0.5, "misinformed": 0.0},
    "c": {"novice": -0.5, "informed": 0.5, "misinformed": 1.0},
    "d": {"novice": -1.0, "informed": 1.0, "misinformed": -0.5},
}

# Table A.7
ENGAGEMENT_BY_CONTEXT = {
    "a": {"guided": 0.0, "collaborative": -1.0, "autonomous": -0.5},
    "b": {"guided": 0.5, "collaborative": -0.5, "autonomous": 0.5},
    "c": {"guided": 0.5, "collaborative": 0.0, "autonomous": 1.0},
    "d": {"guided": 0.5, "collaborative": 1.0, "autonomous": -0.5},
}

# Table A.8
ENGAGEMENT_BY_BLOOM = {
    "a": {"RU": 1.0, "AA": -0.5, "EC": -1.0},
    "b": {"RU": 0.5, "AA": 0.5, "EC": 0.0},
    "c": {"RU": 0.0, "AA": 1.0, "EC": 0.5},
    "d": {"RU": -0.5, "AA": 0.5, "EC": 1.0},
}

# Table A.9
ENGAGEMENT_BY_STAGE = {
    "a": {
        "conceptual_orientation": 0.5,
        "skill_building": -0.5,
        "competency_development": -0.5,
        "comprehensive_mastery": -1.0,
    },
    "b": {
        "conceptual_orientation": -0.5,
        "skill_building": 1.0,
        "competency_development": 0.0,
        "comprehensive_mastery": -0.5,
    },
    "c": {
        "conceptual_orientation": 0.5,
        "skill_building": 0.5,
        "competency_development": 1.0,
        "comprehensive_mastery": 0.5,
    },
    "d": {
        "conceptual_orientation": 0.0,
        "skill_building": -0.5,
        "competency_development": 0.5,
        "comprehensive_mastery": 1.0,
    },
}

# Table A.10
METHOD_BY_SUBJECT = {
    "a": {"formal": 1.0, "natural": -0.5, "humanistic": -1.0, "applied": 0.0},
    "b": {"formal": 0.0, "natural": 1.0, "humanistic": 0.0, "applied": 0.5},
    "c": {"formal": -0.5, "natural": 0.0, "humanistic": 1.0, "applied": 0.5},
    "d": {"formal": 0.5, "natural": 0.5, "humanistic": 0.5, "applied": 0.5},
}

# Table A.11
METHOD_BY_STAGE = {
    "a": {
        "conceptual_orientation": -0.5,
        "skill_building": 1.0,
        "competency_development": 0.5,
        "comprehensive_mastery": 0.0,
    },
    "b": {
        "conceptual_orientation": 1.0,
        "skill_building": 0.5,
        "competency_development": 0.0,
        "comprehensive_mastery": 0.0,
    },
    "c": {
        "conceptual_orientation": 0.5,
        "skill_building": -0.5,
        "competency_development": 0.5,
        "comprehensive_mastery": 0.5,
    },
    "d": {
        "conceptual_orientation": 0.0,
        "skill_building": -0.5,
        "competency_development": 0.5,
        "comprehensive_mastery": 1.0,
    },
}
