"""The kit must return the figures of arXiv:2610.12125, version 3, from the released letters."""

import pytest

from teachingsignal import audit, optimum
from teachingsignal.domains import tutoring


def run(name):
    return audit(tutoring.reference_decisions(name), tutoring.reference_cases(), domain="tutoring")


@pytest.fixture(scope="module")
def audited():
    return run("audited_model")


@pytest.fixture(scope="module")
def before():
    return run("open_model_before")


@pytest.fixture(scope="module")
def after():
    return run("open_model_after")


def column(table, name):
    return {row["decision"]: row[name] for row in table}


def test_mean_score(audited):
    assert len(audited.steps) == 2000
    assert audited.score == pytest.approx(0.294, abs=0.0005)


def test_score_of_each_decision(audited):
    scores = column(audited.summary(), "score")
    assert scores["content_level"] == pytest.approx(0.2888, abs=1e-4)
    assert scores["student_task"] == pytest.approx(0.1955, abs=1e-4)
    assert scores["tutor_role"] == pytest.approx(0.2449, abs=1e-4)
    assert scores["student_engagement"] == pytest.approx(0.3646, abs=1e-4)
    assert scores["disciplinary_method"] == pytest.approx(0.3772, abs=1e-4)


def test_random_baselines(audited):
    random = column(audited.summary(), "random")
    expected = {
        "content_level": 0.146,
        "student_task": 0.135,
        "tutor_role": 0.209,
        "student_engagement": 0.167,
        "disciplinary_method": 0.246,
    }
    for name, value in expected.items():
        assert random[name] == pytest.approx(value, abs=0.0005)


def test_every_published_case_score(audited):
    published = {r["case_id"]: r for r in tutoring.reference_scores()}
    assert len(published) == 2000
    for row in audited.cases():
        for name in ("score", *tutoring.FRAMEWORK.decision_names):
            assert row[name] == pytest.approx(float(published[row["case_id"]][name]), abs=6e-5)


def test_optimizing_the_score_removed_all_variation(before, after):
    first, last = before.sequence()[-1], after.sequence()[-1]
    assert (len(before.steps), len(after.steps)) == (199, 200)
    assert before.score == pytest.approx(0.3006, abs=1e-4)
    assert after.score == pytest.approx(0.4326, abs=1e-4)
    assert first["repetition"] == pytest.approx(0.4999, abs=1e-4)
    assert first["entropy"] == pytest.approx(1.5266, abs=1e-4)
    assert first["cases_with_no_change"] == 0
    assert (last["repetition"], last["entropy"], last["cases_with_no_change"]) == (1, 0, 1)


def test_ties_between_best_options():
    ties = []
    for case in tutoring.reference_cases():
        conditions = tutoring.FRAMEWORK.resolve_conditions(case)
        best = optimum(tutoring.FRAMEWORK, conditions)
        ties.append(sum(len(options) > 1 for options, _ in best.values()))
    assert sum(ties) == 3476
    assert sum(n > 0 for n in ties) == 1769


def test_the_same_task_for_every_learner_after_optimizing(after):
    assert "student_task: option 'b' was chosen in every case." in after.warnings()
