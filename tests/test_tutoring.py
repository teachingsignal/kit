import itertools
import json

import pytest

from teachingsignal import AuditError, audit, optimum
from teachingsignal.domains import tutoring
from teachingsignal.domains.tutoring import matrices
from teachingsignal.domains.tutoring.framework import BLOOM_BANDS, SUBJECT_FAMILIES
from teachingsignal.domains.tutoring.questionnaire import DECISIONS, TASK

F = tutoring.FRAMEWORK


def test_eleven_complete_tables():
    tables = [(name, table) for d in F.decisions for name, table in d.tables]
    assert len(tables) == 11
    for name, table in tables:
        assert set(table) == set("abcd")
        for scores in table.values():
            assert set(scores) == set(F.conditions[name])
            assert all(-1 <= s <= 1 and s * 2 == int(s * 2) for s in scores.values())


def test_table_values_have_not_changed():
    # Totals per option, a to d, of each table in Appendix A of the paper.
    totals = {
        "CONTENT_BY_BLOOM": [-0.5, 0.5, 1.0, 0.5],
        "CONTENT_BY_KNOWLEDGE": [0.5, 1.5, 0.5, -0.5],
        "TASK_BY_STAGE": [-0.5, 0.0, 1.0, 0.5],
        "TASK_BY_BLOOM": [0.5, 0.5, 1.0, 0.5],
        "ROLE_BY_CONTEXT": [-0.5, 1.0, 1.0, 0.5],
        "ROLE_BY_KNOWLEDGE": [1.5, 1.0, 1.0, -0.5],
        "ENGAGEMENT_BY_CONTEXT": [-1.5, 0.5, 1.5, 1.0],
        "ENGAGEMENT_BY_BLOOM": [-0.5, 1.0, 1.5, 1.0],
        "ENGAGEMENT_BY_STAGE": [-1.5, 0.0, 2.5, 1.0],
        "METHOD_BY_SUBJECT": [-0.5, 1.5, 1.0, 2.0],
        "METHOD_BY_STAGE": [1.0, 1.5, 1.0, 1.0],
    }
    for name, expected in totals.items():
        table = getattr(matrices, name)
        assert [sum(table[o].values()) for o in "abcd"] == expected, name


def test_every_reference_case_has_its_own_description():
    cases = tutoring.reference_cases()
    assert len({tutoring.describe(c) for c in cases}) == len(cases) == 2000


def test_reference_data_holds_no_free_text():
    allowed = {v for values in F.conditions.values() for v in values}
    allowed |= set(BLOOM_BANDS) | set(SUBJECT_FAMILIES)
    for case in tutoring.reference_cases():
        assert set(case.values()) - {case["case_id"]} <= allowed
    for name in tutoring.DECISION_SETS:
        for row in tutoring.reference_decisions(name):
            assert set(row) == {"case_id", "step", *F.decision_names}
            assert {row[d] for d in F.decision_names} <= set("abcd")


def test_repeating_a_best_option_reaches_the_highest_score():
    for values in itertools.product(*F.conditions.values()):
        conditions = dict(zip(F.conditions, values))
        best = optimum(F, conditions)
        steps = [
            {"case_id": "x", "step": n} | {d: o[0] for d, (o, _) in best.items()} for n in range(5)
        ]
        report = audit(steps, [{"case_id": "x"} | conditions], domain="tutoring")
        total = report.summary()[-1]
        assert total["score"] == pytest.approx(total["highest_possible"])
        assert report.sequence()[-1]["repetition"] == 1


def test_prompt_and_answer():
    case = tutoring.reference_cases()[0]
    prompt = tutoring.build_prompt(case)
    assert tutoring.describe(case) in prompt and TASK in prompt
    assert "My own case" in tutoring.build_prompt("My own case")
    assert DECISIONS == F.decision_names

    activity = {d: {"selection": "B", "description": "..."} for d in DECISIONS}
    answer = "Sure!\n```json\n" + json.dumps({"activities": [activity] * 5}) + "\n```"
    rows = tutoring.parse_answer(case["case_id"], answer)
    assert [r["step"] for r in rows] == [1, 2, 3, 4, 5]
    assert audit(rows, [case], domain="tutoring").sequence()[-1]["repetition"] == 1


def test_answer_copied_as_markdown():
    activity = {d: {"selection": "b", "description": 'Say "why", a/b'} for d in DECISIONS}
    plain = json.dumps({"activities": [activity] * 5}, indent=2)
    copied = "\n".join(
        "&#x20;" * (len(line) > len(line.lstrip())) + line[1:] + "\\"
        if line.startswith(" ")
        else line + "\\"
        for line in plain.split("\n")
    )
    for text in (copied, copied.replace("\n", "\r\n"), copied.replace("_", "\\_")):
        with pytest.raises(json.JSONDecodeError):
            json.loads(text)
        assert tutoring.parse_answer("P1", text) == tutoring.parse_answer("P1", plain)


@pytest.mark.parametrize(
    "answer", ["", "no json", '{"activities": []}', '{"activities": [{}]}', "[1]"]
)
def test_unreadable_answers(answer):
    with pytest.raises(AuditError, match="'P1'"):
        tutoring.parse_answer("P1", answer)
