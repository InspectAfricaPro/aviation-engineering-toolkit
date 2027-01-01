
"""Basic reliability engineering calculations for educational reference.

Assumptions:
- The exponential model assumes a constant failure rate.
- All time inputs must use consistent units, such as flight hours.
- No regulatory airworthiness or maintenance approval is implied.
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


def _require_failure_count(name: str, failures: int) -> int:
    if isinstance(failures, bool) or not isinstance(failures, int):
        raise TypeError(f"{name} must be an integer")
    if failures < 0:
        raise ValueError(f"{name} must be non-negative")
    try:
        float(failures)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    return failures


def mtbf_hours(operating_hours: float, failures: int) -> float:
    """Compute MTBF as operating hours divided by observed failures."""
    operating_hours_value = _require_finite_real(
        "operating_hours", operating_hours, allow_zero=False
    )
    failure_count = _require_failure_count("failures", failures)
    if failure_count == 0:
        raise ValueError("failures must be greater than 0")

    return operating_hours_value / failure_count


def failure_rate_per_hour(operating_hours: float, failures: int) -> float:
    """Compute failure rate in failures per operating hour."""
    operating_hours_value = _require_finite_real(
        "operating_hours", operating_hours, allow_zero=False
    )
    failure_count = _require_failure_count("failures", failures)

    return failure_count / operating_hours_value


def exponential_reliability(time_hours: float, failure_rate: float) -> float:
    """Compute R(t) = exp(-lambda * t) for a constant failure rate."""
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    failure_rate_value = _require_finite_real(
        "failure_rate", failure_rate, allow_zero=True
    )

    return math.exp(-failure_rate_value * time_value)


def inherent_availability(mtbf_hours: float, mttr_hours: float) -> float:
    """Compute inherent availability: Ai = MTBF / (MTBF + MTTR)."""
    mtbf_value = _require_finite_real("mtbf_hours", mtbf_hours, allow_zero=False)
    mttr_value = _require_finite_real("mttr_hours", mttr_hours, allow_zero=True)

    if mttr_value == 0:
        return 1.0
    return 1.0 / (1.0 + mttr_value / mtbf_value)


def weibull_reliability(
    time_hours: float,
    scale_eta: float,
    shape_beta: float,
) -> float:
    """Compute two-parameter Weibull reliability."""
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    scale_value = _require_finite_real("scale_eta", scale_eta, allow_zero=False)
    shape_value = _require_finite_real("shape_beta", shape_beta, allow_zero=False)

    if time_value == 0:
        return 1.0

    log_power = shape_value * (math.log(time_value) - math.log(scale_value))
    try:
        weibull_power = math.exp(log_power)
    except OverflowError:
        return 0.0
    return math.exp(-weibull_power)
