"""Behavior of the generic core, with a tiny invented framework."""

import pytest

from teachingsignal import (
    AuditError,
    Decision,
    Derived,
    Framework,
    audit,
    entropy,
    load_domain,
    optimum,
    repetition,
)

TOY = Framework(
    name="toy",
    conditions={"weather": ("dry", "wet")},
    derived={"weather": Derived("sky", {"sunny": "dry", "rain": "wet"})},
    decisions=(
        Decision(
            "shoes",
            "Shoes",
            {"a": "sandals", "b": "boots", "c": "sneakers"},
            (
                (
                    "weather",
                    {
                        "a": {"dry": 1, "wet": -1},
                        "b": {"dry": 0, "wet": 1},
                        "c": {"dry": 1, "wet": 0},
                    },
                ),
            ),
        ),
    ),
)
CASES = [{"case_id": "1", "weather": "dry"}, {"case_id": "2", "sky": "rain"}]


def rows(case, letters):
    return [{"case_id": case, "step": n, "shoes": x} for n, x in enumerate(letters, 1)]


def test_repetition_and_entropy():
    assert (repetition("aaaaa"), entropy("aaaaa")) == (1.0, 0.0)
    assert (repetition("aabb"), entropy("aabb")) == (0.5, 1.0)


def test_optimum_returns_ties():
    assert optimum(TOY, {"weather": "dry"}) == {"shoes": (("a", "c"), 1.0)}
    assert optimum(TOY, {"weather": "wet"}) == {"shoes": (("b",), 1.0)}


def test_scores_and_baseline():
    report = audit(rows("1", "ab") + rows("2", "bb"), CASES, domain=TOY)
    row = report.summary()[0]
    assert row["score"] == pytest.approx(0.75)
    assert row["random"] == pytest.approx((2 / 3 + 0) / 2)
    assert row["highest_possible"] == 1
    assert report.score == pytest.approx(0.75)


def test_repetition_warning_counts_cases():
    report = audit(rows("1", "aaaaa") + rows("2", "bbbba"), CASES, domain=TOY)
    assert "shoes: same choice in 5 of 5 steps in 1 of 2 cases." in report.warnings()


def test_single_step_cases_do_not_count_as_repetition():
    report = audit(rows("1", "a") + rows("2", "ba"), CASES, domain=TOY)
    assert report.sequence()[0]["repetition"] == 0.5
    assert any("single step" in w for w in report.warnings())
    alone = audit(rows("1", "a"), CASES, domain=TOY)
    assert alone.sequence()[0]["repetition"] is None
    assert "n/a" in str(alone.sequence())


def test_steps_are_ordered_and_letters_normalized():
    report = audit(list(reversed(rows("1", [" A", "b "]))), CASES, domain=TOY)
    assert [s["shoes"] for s in report.steps["1"]] == ["a", "b"]


@pytest.mark.parametrize("separator", [",", ";"])
def test_csv_files(tmp_path, separator):
    decisions, conditions = tmp_path / "d.csv", tmp_path / "c.csv"
    decisions.write_text("case_id,step,shoes\n1,1,a\n1,2,c\n".replace(",", separator), "utf-8-sig")
    conditions.write_text("case_id,weather\n1,dry\n".replace(",", separator), "utf-8")
    report = audit(decisions, str(conditions), domain=TOY)
    assert report.score == 1
    report.cases().to_csv(tmp_path / "out.csv")
    assert (tmp_path / "out.csv").read_text().startswith("case_id,steps,score,shoes")


@pytest.mark.parametrize(
    "decisions, conditions, message",
    [
        (rows("1", "z"), CASES, "'z' is not an option. Use one of: a, b, c"),
        (rows("1", [None]), CASES, "is not an option"),
        (rows("9", "a"), CASES, "no conditions, for example '9'"),
        (rows("1", "a") * 2, CASES, "appears twice"),
        ([{"case_id": "1", "step": "x", "shoes": "a"}], CASES, "whole number"),
        ([{"case_id": "1", "step": "", "shoes": "a"}], CASES, "whole number"),
        ([{"case_id": "1", "step": 1}], CASES, "missing column(s): shoes"),
        ([], CASES, "no rows"),
        (rows("1", "a"), [{"case_id": "1", "weather": "snow"}], "Use one of: dry, wet"),
        (rows("1", "a"), [{"case_id": "1", "sky": "fog"}], "Or fill in the column 'weather'"),
        (rows("1", "a"), [{"case_id": "1", "sky": "rain", "weather": "dry"}], "does not match"),
        (rows("1", "a"), [{"case_id": "1"}], "'weather' (or 'sky') is missing"),
        (rows("1", "a"), CASES + CASES, "appears twice"),
    ],
)
def test_errors_say_what_to_correct(decisions, conditions, message):
    with pytest.raises(AuditError) as error:
        audit(decisions, conditions, domain=TOY)
    assert message in str(error.value)


def test_unknown_domain():
    with pytest.raises(AuditError, match="no domain called 'cooking'"):
        load_domain("cooking")
