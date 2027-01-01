"""Reference maintenance performance indicators.

These calculations are unit-neutral and intended for educational or research
use. They do not establish operational targets or approved maintenance criteria.
"""

from __future__ import annotations

import math
from numbers import Real


def _require_finite_real(name: str, value: Real, *, allow_zero: bool) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")

    try:
        numeric_value = float(value)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    if not math.isfinite(numeric_value):
        raise ValueError(f"{name} must be finite")

    if allow_zero:
        if numeric_value < 0:
            raise ValueError(f"{name} must be non-negative")
    elif numeric_value <= 0:
        raise ValueError(f"{name} must be greater than 0")

    return numeric_value


def _require_count(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    try:
        float(value)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    return value


def mean_time_to_repair(total_repair_time: float, repair_actions: int) -> float:
    """Calculate mean time to repair.

    Uses ``MTTR = total_repair_time / repair_actions``. The time and resulting
    MTTR use the same unit.

    Raises:
        TypeError: If the repair time is not real or the repair action count is
            not an integer.
        ValueError: If inputs are non-finite, outside valid ranges, or the
            repair action count is zero.
    """
    repair_time = _require_finite_real(
        "total_repair_time", total_repair_time, allow_zero=True
    )
    actions = _require_count("repair_actions", repair_actions)
    if actions == 0:
        raise ValueError("repair_actions must be greater than 0")

    return repair_time / actions


def maintenance_completion_rate(
    completed_actions: int,
    planned_actions: int,
) -> float:
    """Calculate the fraction of planned maintenance actions completed.

    Uses ``completion_rate = completed_actions / planned_actions``.

    Completed actions may not exceed planned actions.
    """
    completed = _require_count("completed_actions", completed_actions)
    planned = _require_count("planned_actions", planned_actions)
    if planned == 0:
        raise ValueError("planned_actions must be greater than 0")
    if completed > planned:
        raise ValueError("completed_actions must not exceed planned_actions")

    return completed / planned


def utilization_ratio(
    actual_utilization: float,
    planned_utilization: float,
) -> float:
    """Calculate actual utilization relative to planned utilization.

    Uses ``ratio = actual_utilization / planned_utilization``. Both inputs use
    the same time or usage unit.

    A ratio greater than one indicates actual utilization exceeded the planned
    value according to the supplied inputs.
    """
    actual = _require_finite_real(
        "actual_utilization", actual_utilization, allow_zero=True
    )
    planned = _require_finite_real(
        "planned_utilization", planned_utilization, allow_zero=False
    )

    return actual / planned
