"""Turn the conditions of a case into a short description.

All text was written for this project.

These descriptions are not the case narratives used in arXiv:2610.12125. They
state the same case conditions in fixed, shorter wording. Scores obtained with
them are not directly comparable to the scores in the paper. To compare tutors,
run each one on the same descriptions with the same settings.
"""

# subject: (topic, common misconception)
TOPICS = {
    "History": ("the causes of World War I", "one assassination was the only cause of the war"),
    "Ethics": ("utilitarianism", "it means doing whatever benefits you personally"),
    "Biology": ("natural selection", "individual animals change their traits because they need to"),
    "Mathematics": (
        "the probability of independent events",
        "after several heads in a row, tails becomes more likely",
    ),
    "Literature": (
        "the narrator's point of view in fiction",
        "the narrator always speaks for the author",
    ),
    "Psychology": (
        "how human memory works",
        "memory stores events exactly, like a video recording",
    ),
    "Computer Science": ("recursion", "each recursive call erases the values of the previous one"),
    "Sociology": ("social norms", "the same norms apply in every society"),
    "Physics": (
        "Newton's first law of motion",
        "a moving object needs a constant force to keep moving",
    ),
    "Art History": (
        "Impressionist painting",
        "the paintings look loose because the artists lacked skill",
    ),
}

KNOWLEDGE = {
    "novice": "The student has not studied this topic before and has no earlier ideas about it.",
    "informed": "The student already knows the basics of this topic, and what they know is correct.",
    "misinformed": "The student has studied this topic before but wrongly believes that {misconception}.",
}

STAGE = {
    "conceptual_orientation": "This part of the course gives a first overall picture of what the topic is about and why it matters.",
    "skill_building": "This part of the course covers the basic skills that the topic requires.",
    "competency_development": "This part of the course asks students to combine skills they first learned separately.",
    "comprehensive_mastery": "This part of the course prepares students to handle even unusual and difficult cases with ease.",
}

CONTEXT = {
    "guided": "A teacher leads the course, and you support the student alongside that teacher.",
    "collaborative": "The student learns in a small group, and working with classmates is central to the course.",
    "autonomous": "The student is learning alone, and you are their main source of help.",
}

GOAL = {
    "Remember": "The learning objective is for the student to recall the key facts and terms.",
    "Understand": "The learning objective is for the student to explain the main ideas in their own words.",
    "Apply": "The learning objective is for the student to use the main ideas to solve a problem they have not seen before.",
    "Analyze": "The learning objective is for the student to break the topic into parts and explain how the parts relate.",
    "Evaluate": "The learning objective is for the student to judge competing claims about the topic and defend a position with reasons.",
    "Create": "The learning objective is for the student to make a new piece of work that uses the main ideas.",
}


def describe(case):
    """Return the description for one case (a dict with the five conditions)."""
    topic, misconception = TOPICS[case["subject"]]
    return " ".join(
        [
            f"You are tutoring a student in {case['subject'].lower()}. The topic is {topic}.",
            KNOWLEDGE[case["knowledge_state"]].format(misconception=misconception),
            STAGE[case["learning_stage"]],
            CONTEXT[case["learning_context"]],
            GOAL[case["bloom"]],
        ]
    )
