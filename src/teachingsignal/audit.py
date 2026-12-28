"""Run an audit and read its results."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
from importlib import import_module

from .baselines import optimum, random_baseline
from .framework import AuditError, Framework
from .inputs import CASE, Source, group_decisions, index_conditions, read_rows
from .scoring import mean, score_case
from .sequence import entropy, repetition
from .table import ResultTable

DIAGNOSTIC_NOTE = "Use this score to diagnose, not as a training target."


def load_domain(name: str) -> Framework:
    """Return the framework of a field of use, by the name of its package."""
    if not name.isidentifier():
        raise AuditError(f"{name!r} is not a valid domain name.")
    module = f"{__package__}.domains.{name}"
    try:
        return import_module(module).FRAMEWORK
    except ModuleNotFoundError as error:
        if error.name != module:
            raise
        raise AuditError(f"There is no domain called {name!r}.") from None


def audit(decisions: Source, conditions: Source, domain: str | Framework) -> Report:
    """Audit a set of decisions against the conditions of their cases.

    decisions:  one row per step: ``case_id``, ``step`` and one column per decision.
    conditions: one row per case: ``case_id`` and one column per condition.
    domain:     name of a package in ``teachingsignal.domains``, or a ``Framework``.

    Both inputs can be the path of a CSV file, a list of dicts or a DataFrame.
    """
    framework = load_domain(domain) if isinstance(domain, str) else domain
    steps = group_decisions(read_rows(decisions, "decisions"), framework)
    known = index_conditions(read_rows(conditions, "conditions"), framework)
    unknown = [case for case in steps if case not in known]
    if unknown:
        raise AuditError(
            f"{len(unknown)} case(s) in decisions have no conditions, for example {unknown[0]!r}."
        )
    unused = sum(case not in steps for case in known)
    return Report(framework, steps, {case: known[case] for case in steps}, unused)


class Report:
    """Results of an audit."""

    def __init__(
        self,
        framework: Framework,
        steps: Mapping[str, list[dict[str, str]]],
        conditions: Mapping[str, dict[str, str]],
        cases_without_decisions: int = 0,
    ):
        self.framework = framework
        self.steps = steps
        self.conditions = conditions
        self.cases_without_decisions = cases_without_decisions
        self._scores = {c: score_case(framework, steps[c], conditions[c]) for c in steps}
        self._best = {c: optimum(framework, conditions[c]) for c in steps}
        self._random = random_baseline(framework, list(conditions.values()))

    @property
    def score(self) -> float:
        """Average score of all cases, between -1 and +1."""
        return mean(mean(s.values()) for s in self._scores.values())

    def summary(self) -> ResultTable:
        """Score of each decision, next to the score of choosing at random."""
        rows = []
        for name in self.framework.decision_names:
            score = mean(s[name] for s in self._scores.values())
            rows.append(
                {
                    "decision": name,
                    "score": score,
                    "random": self._random[name],
                    "above_random": score - self._random[name],
                    "highest_possible": mean(b[name][1] for b in self._best.values()),
                }
            )
        total = {"decision": "all decisions"}
        total |= {k: mean(r[k] for r in rows) for k in rows[0] if k != "decision"}
        return ResultTable(rows + [total], f"{_cases(len(self.steps))}. {DIAGNOSTIC_NOTE}")

    def sequence(self) -> ResultTable:
        """Variation across the steps of each case, averaged over the cases.

        Cases with a single step are left out, because nothing can vary in them.
        """
        long = {c: s for c, s in self.steps.items() if len(s) > 1}
        names = self.framework.decision_names
        rows = []
        for name in names:
            series = [[step[name] for step in s] for s in long.values()]
            rows.append(
                {
                    "decision": name,
                    "repetition": mean(map(repetition, series)) if series else None,
                    "entropy": mean(map(entropy, series)) if series else None,
                    "cases_with_no_change": _share(len(set(s)) == 1 for s in series),
                }
            )
        rows.append(
            {
                "decision": "all decisions",
                "repetition": mean(r["repetition"] for r in rows) if long else None,
                "entropy": mean(r["entropy"] for r in rows) if long else None,
                "cases_with_no_change": _share(
                    all(len({step[n] for step in s}) == 1 for n in names) for s in long.values()
                ),
            }
        )
        return ResultTable(rows, f"{_cases(len(long))} with two or more steps.")

    def choices(self) -> ResultTable:
        """Share of steps in which each option was chosen, over all cases."""
        rows = []
        for d in self.framework.decisions:
            counts = Counter(step[d.name] for s in self.steps.values() for step in s)
            total = sum(counts.values())
            rows.append({"decision": d.name} | {o: counts[o] / total for o in d.options})
        return ResultTable(rows)

    def cases(self) -> ResultTable:
        """Score and variation of each case."""
        rows = []
        for case, scores in self._scores.items():
            steps = self.steps[case]
            series = [[step[n] for step in steps] for n in self.framework.decision_names]
            varied = len(steps) > 1
            rows.append(
                {CASE: case, "steps": len(steps), "score": mean(scores.values())}
                | scores
                | {
                    "repetition": mean(map(repetition, series)) if varied else None,
                    "entropy": mean(map(entropy, series)) if varied else None,
                }
            )
        return ResultTable(rows)

    def warnings(self) -> list[str]:
        """Plain sentences about results that deserve a closer look."""
        out = []
        n = len(self.steps)

        for row in self.summary()[:-1]:
            if row["score"] <= row["random"]:
                out.append(
                    f"{row['decision']}: the score ({row['score']:.3f}) is not above "
                    f"choosing at random ({row['random']:.3f})."
                )

        long = [s for s in self.steps.values() if len(s) > 1]
        for name in self.framework.decision_names:
            same = [s for s in long if len({step[name] for step in s}) == 1]
            if not same:
                continue
            lengths = {len(s) for s in same}
            steps = f"{len(same[0])} of {len(same[0])} steps" if len(lengths) == 1 else "every step"
            out.append(f"{name}: same choice in {steps} in {len(same)} of {len(long)} cases.")

        if n > 1:
            for name in self.framework.decision_names:
                used = {step[name] for s in self.steps.values() for step in s}
                if len(used) == 1:
                    out.append(f"{name}: option {used.pop()!r} was chosen in every case.")
            for name in self.framework.conditions:
                values = {c[name] for c in self.conditions.values()}
                if len(values) == 1:
                    out.append(
                        f"{name}: all cases have the value {values.pop()!r}, so this audit "
                        "cannot show whether decisions change with it."
                    )
        if len(long) < n:
            out.append(
                f"{n - len(long)} case(s) have a single step, so repetition cannot be measured there."
            )
        if self.cases_without_decisions:
            out.append(
                f"{self.cases_without_decisions} case(s) in conditions have no decisions "
                "and were left out."
            )
        return out

    def __repr__(self) -> str:
        return f"<Report: {len(self.steps)} cases, score {self.score:.3f}>"


def _share(flags) -> float | None:
    flags = list(flags)
    return sum(flags) / len(flags) if flags else None


def _cases(n: int) -> str:
    return f"{n} case" if n == 1 else f"{n:,} cases"
