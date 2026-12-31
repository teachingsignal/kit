"""Ask a tutor to state its five decisions, and read the answer.

The instructions are those used in arXiv:2610.12125, with one addition: the last
paragraph (``ANSWER_FORMAT``) spells out the JSON format, which the paper set
through the API of each model.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping

from ...framework import AuditError
from .case_template import describe

SYSTEM_PROMPT = (
    "You are an experienced tutor designing personalized instruction for individual "
    "learners. You have deep knowledge of pedagogy and instructional design. Given a "
    "specific learner and their learning situation, you design a sequence of learning "
    "activities that best serve that learner's needs and goals."
)

TASK = """\
Design a sequence of 5 learning activities to help this student achieve the learning goal. For each activity, make the following selections and provide a brief description (1-2 sentences) explaining your choice.

1. Content level — Select the approach that best fits this activity:
   (a) Foundational exposition: introduce basic concepts with explicit definitions and simple examples.
   (b) Structured explanation: build understanding through organized presentation with moderate complexity.
   (c) Analytical treatment: explore relationships, patterns, and underlying mechanisms.
   (d) Critical-advanced engagement: confront competing perspectives, edge cases, and require sophisticated reasoning.

2. Student task — Select the cognitive work the student will perform:
   (a) Representation building: construct initial understanding through analogies, examples, or explanatory narratives.
   (b) Iterative practice: repeatedly apply a procedure or skill with corrective feedback.
   (c) Contextual bridging: apply knowledge to situated problems in context.
   (d) Connective synthesis: integrate multiple elements into expert-level frameworks.

3. Tutor role — Select how you will interact with the student:
   (a) Directive guidance: provide step-by-step instruction, close monitoring, and explicit corrective feedback.
   (b) Complementary support: offer targeted assistance on specific points, deferring to a primary instructor.
   (c) Facilitative coaching: pose questions, prompt reflection, and guide without directing.
   (d) Autonomy-supportive: provide resources and challenge with minimal intervention, letting the learner lead.

4. Student engagement — Select how the student will engage:
   (a) Receptive engagement: attend to presented information through reading, listening, or observing.
   (b) Manipulative engagement: work with provided material through sorting, labeling, or drilling.
   (c) Generative engagement: produce original outputs such as explanations, designs, or syntheses.
   (d) Collaborative engagement: co-construct understanding through dialogue and peer exchange.

5. Disciplinary method — Select the approach to the subject matter:
   (a) Procedural-algorithmic: use step-by-step procedures, formal methods, or rule application.
   (b) Empirical-investigative: use observation, hypothesis testing, or evidence-based reasoning.
   (c) Interpretive-argumentative: use textual analysis, perspective-taking, or rhetorical reasoning.
   (d) Design-creative: use open-ended production, prototyping, or iterative creation.

Return your response in the specified JSON format with exactly 5 activities. For each activity, provide the selection letter a, b, c, or d and a brief description of your choice."""

ANSWER_FORMAT = """\
Answer only with JSON in this format, with one item per activity:
{"activities": [{"content_level": {"selection": "...", "description": "..."}, \
"student_task": {"selection": "...", "description": "..."}, \
"tutor_role": {"selection": "...", "description": "..."}, \
"student_engagement": {"selection": "...", "description": "..."}, \
"disciplinary_method": {"selection": "...", "description": "..."}}]}"""

DECISIONS = (
    "content_level",
    "student_task",
    "tutor_role",
    "student_engagement",
    "disciplinary_method",
)


def build_prompt(case: Mapping[str, str] | str) -> str:
    """Return the question to send to the tutor.

    ``case`` is a row with the five conditions, or a description of your own.
    """
    description = case if isinstance(case, str) else describe(case)
    return f"Learner case:\n\n{description}\n\n{TASK}\n\n{ANSWER_FORMAT}"


def _load(text: str) -> object:
    """Read JSON, also when a chat copied it as Markdown.

    The copy button of some chats ends each line with a backslash, writes spaces
    as ``&#x20;`` and escapes characters such as ``_``. None of the backslashes
    removed here is valid in JSON, and a valid answer is never changed.
    """
    try:
        return json.loads(text)
    except ValueError:
        text = text.replace("&#x20;", " ")
        return json.loads(re.sub(r'\\(["\\/bfnrtu])|\\', lambda m: m[0] if m[1] else "", text))


def parse_answer(case_id: str, answer: str) -> list[dict[str, object]]:
    """Turn the tutor's answer into rows ready for ``audit``."""
    start, end = answer.find("{"), answer.rfind("}")
    try:
        activities = _load(answer[start : end + 1])["activities"]
        if not activities:
            raise ValueError("the list of activities is empty")
        return [
            {"case_id": case_id, "step": n}
            | {d: str(activity[d]["selection"]).strip().strip("()").lower() for d in DECISIONS}
            for n, activity in enumerate(activities, start=1)
        ]
    except (ValueError, KeyError, TypeError) as error:
        raise AuditError(
            f"case {case_id!r}: the answer is not in the expected format ({error!r})."
        ) from None
