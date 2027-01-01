"""Maintenance interval and utilization calculations.

All time inputs in a calculation must use the same unit. The module uses
synthetic/reference calculations only and does not establish maintenance
requirements or operational decisions.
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


def interval_utilization(
    usage_since_interval_start: float,
    interval_limit: float,
) -> float:
    """Calculate fractional interval utilization.

    Uses ``utilization = usage_since_interval_start / interval_limit``.
    Both arguments use the same time or usage unit.

    A result greater than one means the configured interval limit has been
    exceeded according to the supplied values.
    """
    usage = _require_finite_real(
        "usage_since_interval_start", usage_since_interval_start, allow_zero=True
    )
    interval = _require_finite_real("interval_limit", interval_limit, allow_zero=False)

    return usage / interval


def interval_remaining(
    interval_limit: float,
    usage_since_interval_start: float,
) -> float:
    """Calculate remaining usage before a configured interval limit.

    Uses ``remaining = interval_limit - usage_since_interval_start``.
    Both arguments use the same time or usage unit.

    The result is negative when the supplied usage exceeds the interval limit.
    """
    interval = _require_finite_real("interval_limit", interval_limit, allow_zero=False)
    usage = _require_finite_real(
        "usage_since_interval_start", usage_since_interval_start, allow_zero=True
    )

    return interval - usage


def projected_utilization(
    current_usage: float,
    interval_limit: float,
    additional_usage: float,
) -> float:
    """Calculate utilization after planned additional usage.

    Uses ``(current_usage + additional_usage) / interval_limit``. All arguments
    use the same time or usage unit.

    This is a reference planning calculation, not an approved maintenance
    decision.
    """
    usage = _require_finite_real("current_usage", current_usage, allow_zero=True)
    interval = _require_finite_real("interval_limit", interval_limit, allow_zero=False)
    additional = _require_finite_real(
        "additional_usage", additional_usage, allow_zero=True
    )

    return (usage + additional) / interval
