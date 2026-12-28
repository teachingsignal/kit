"""Generic description of what is audited: conditions, decisions and tables.

Nothing in this module is specific to a field of use. Each field lives in its
own package under ``teachingsignal.domains``.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

# table[option][condition value] -> score between -1 and +1
Table = Mapping[str, Mapping[str, float]]


class AuditError(ValueError):
    """The input cannot be audited. The message says what to correct."""


@dataclass(frozen=True)
class Decision:
    """One decision: its options and the tables that score them.

    ``tables`` holds (condition name, table) pairs. The score of an option is
    the plain average of the tables.
    """

    name: str
    label: str
    options: Mapping[str, str]
    tables: tuple[tuple[str, Table], ...]

    def score(self, option: str, conditions: Mapping[str, str]) -> float:
        if option not in self.options:
            raise AuditError(
                f"{self.name}: {option!r} is not an option. Use one of: {', '.join(self.options)}."
            )
        values = [table[option][conditions[name]] for name, table in self.tables]
        return sum(values) / len(values)


@dataclass(frozen=True)
class Derived:
    """A condition that can be worked out from a more detailed column."""

    source: str
    mapping: Mapping[str, str]


@dataclass(frozen=True)
class Framework:
    """A set of decisions and the conditions they are scored against."""

    name: str
    decisions: tuple[Decision, ...]
    conditions: Mapping[str, tuple[str, ...]]
    derived: Mapping[str, Derived] = field(default_factory=dict)

    @property
    def decision_names(self) -> tuple[str, ...]:
        return tuple(d.name for d in self.decisions)

    def resolve_conditions(self, row: Mapping[str, str], where: str = "case") -> dict[str, str]:
        """Return the scoring conditions of one row, checked against the framework."""
        out = {}
        for name, allowed in self.conditions.items():
            value = _clean(row.get(name))
            rule = self.derived.get(name)
            detail = _clean(row.get(rule.source)) if rule else ""
            if rule and detail:
                if detail in rule.mapping:
                    from_detail = rule.mapping[detail]
                    if value and value != from_detail:
                        raise AuditError(
                            f"{where}: {name}={value!r} does not match {rule.source}={detail!r}, "
                            f"which corresponds to {from_detail!r}."
                        )
                    value = from_detail
                elif not value:
                    raise AuditError(
                        f"{where}: {rule.source}={detail!r} is not known. Use one of: "
                        f"{', '.join(rule.mapping)}. Or fill in the column {name!r} with one of: "
                        f"{', '.join(allowed)}."
                    )
            if not value:
                hint = f" (or {rule.source!r})" if rule else ""
                raise AuditError(f"{where}: the condition {name!r}{hint} is missing.")
            if value not in allowed:
                raise AuditError(
                    f"{where}: {name}={value!r} is not valid. Use one of: {', '.join(allowed)}."
                )
            out[name] = value
        return out


def _clean(value) -> str:
    return "" if value is None else str(value).strip()
