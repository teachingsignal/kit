"""Read decisions and conditions from CSV files or from lists of rows."""

from __future__ import annotations

import csv
import io
import os
from collections.abc import Iterable, Mapping

from .framework import AuditError, Framework

CASE = "case_id"
STEP = "step"

Source = str | os.PathLike | Iterable[Mapping[str, object]]


def read_rows(source: Source, name: str) -> list[dict[str, str]]:
    """Return the rows of a CSV file, a list of dicts or a pandas DataFrame."""
    if isinstance(source, (str, os.PathLike)):
        # utf-8-sig also accepts files exported by Excel
        with open(source, newline="", encoding="utf-8-sig") as f:
            text = f.read()
        header = text.split("\n", 1)[0]
        delimiter = ";" if header.count(";") > header.count(",") else ","
        rows = list(csv.DictReader(io.StringIO(text), delimiter=delimiter))
    elif hasattr(source, "to_dict"):
        rows = source.to_dict("records")
    else:
        rows = [dict(r) for r in source]
    if not rows:
        raise AuditError(f"{name}: there are no rows.")
    return [{str(k).strip(): _text(v) for k, v in r.items() if k is not None} for r in rows]


def group_decisions(
    rows: list[dict[str, str]], framework: Framework
) -> dict[str, list[dict[str, str]]]:
    """Return the ordered steps of each case, checking every choice."""
    needed = [CASE, STEP, *framework.decision_names]
    missing = [c for c in needed if c not in rows[0]]
    if missing:
        raise AuditError(f"decisions: missing column(s): {', '.join(missing)}.")

    options = {d.name: d.options for d in framework.decisions}
    cases: dict[str, dict[int, dict[str, str]]] = {}
    for n, row in enumerate(rows, start=1):
        where = f"decisions, row {n}"
        case = row[CASE]
        if not case:
            raise AuditError(f"{where}: case_id is empty.")
        try:
            step = float(row[STEP])
            if step != int(step):
                raise ValueError
            step = int(step)
        except (ValueError, OverflowError):
            raise AuditError(f"{where}: step must be a whole number, not {row[STEP]!r}.") from None
        if step in cases.setdefault(case, {}):
            raise AuditError(f"{where}: step {step} of case {case!r} appears twice.")
        choices = {}
        for name, allowed in options.items():
            choice = (row.get(name) or "").lower()
            if choice not in allowed:
                raise AuditError(
                    f"{where}: {name}={choice!r} is not an option. "
                    f"Use one of: {', '.join(allowed)}."
                )
            choices[name] = choice
        cases[case][step] = choices
    return {case: [steps[s] for s in sorted(steps)] for case, steps in cases.items()}


def index_conditions(rows: list[dict[str, str]], framework: Framework) -> dict[str, dict[str, str]]:
    """Return the checked conditions of each case."""
    if CASE not in rows[0]:
        raise AuditError("conditions: missing column: case_id.")
    out = {}
    for n, row in enumerate(rows, start=1):
        case = row[CASE]
        if not case:
            raise AuditError(f"conditions, row {n}: case_id is empty.")
        if case in out:
            raise AuditError(f"conditions, row {n}: case {case!r} appears twice.")
        out[case] = framework.resolve_conditions(row, where=f"conditions, case {case!r}")
    return out


def _text(value) -> str:
    # `value != value` is true only for NaN, the empty cell of a DataFrame
    return "" if value is None or value != value else str(value).strip()
