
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
    """Compute mean operating time per observed failure.

    The calculation is ``MTBF = operating_hours / failures``. Inputs must use
    one consistent time unit. A finite MTBF cannot be derived from zero failures.

    Raises:
        TypeError: If ``operating_hours`` is not real or ``failures`` is not an
            integer.
        ValueError: If an input is non-finite, non-positive where required, or
            if ``failures`` is zero.
    """
    operating_hours_value = _require_finite_real(
        "operating_hours", operating_hours, allow_zero=False
    )
    failure_count = _require_failure_count("failures", failures)
    if failure_count == 0:
        raise ValueError("failures must be greater than 0")

    return operating_hours_value / failure_count


def failure_rate_per_hour(operating_hours: float, failures: int) -> float:
    """Compute observed failures per operating hour.

    The calculation is ``lambda = failures / operating_hours``. Use one
    consistent time unit for all time-based calculations.

    Raises:
        TypeError: If ``operating_hours`` is not real or ``failures`` is not an
            integer.
        ValueError: If an input is non-finite or outside the valid range.
    """
    operating_hours_value = _require_finite_real(
        "operating_hours", operating_hours, allow_zero=False
    )
    failure_count = _require_failure_count("failures", failures)

    return failure_count / operating_hours_value


def exponential_reliability(time_hours: float, failure_rate: float) -> float:
    """Compute exponential reliability under a constant failure-rate assumption.

    The calculation is ``R(t) = exp(-lambda * t)``. ``time_hours`` and the
    reciprocal of ``failure_rate`` must use the same time unit.

    Raises:
        TypeError: If either argument is not a real number.
        ValueError: If either argument is non-finite or negative.
    """
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    failure_rate_value = _require_finite_real(
        "failure_rate", failure_rate, allow_zero=True
    )

    return math.exp(-failure_rate_value * time_value)


def inherent_availability(mtbf_hours: float, mttr_hours: float) -> float:
    """Compute inherent availability from MTBF and MTTR.

    The calculation is ``Ai = MTBF / (MTBF + MTTR)``. The two time arguments
    must use the same unit. This simplified model does not include other
    maintenance or operational effects.

    Raises:
        TypeError: If either argument is not a real number.
        ValueError: If either argument is non-finite or outside the valid range.
    """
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
    """Compute two-parameter Weibull reliability.

    Uses ``R(t) = exp(-(t / eta)^beta)``. ``time_hours`` and ``scale_eta`` must
    use the same unit, and ``shape_beta`` is dimensionless.
    """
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


def weibull_cdf(
    time_hours: float,
    scale_eta: float,
    shape_beta: float,
) -> float:
    """Compute the two-parameter Weibull cumulative distribution function.

    Uses ``F(t) = 1 - exp(-(t / eta)^beta)``. At ``t = 0``, the CDF is zero.
    """
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    scale_value = _require_finite_real("scale_eta", scale_eta, allow_zero=False)
    shape_value = _require_finite_real("shape_beta", shape_beta, allow_zero=False)

    if time_value == 0:
        return 0.0

    log_power = shape_value * (math.log(time_value) - math.log(scale_value))
    try:
        weibull_power = math.exp(log_power)
    except OverflowError:
        return 1.0
    return -math.expm1(-weibull_power)


def weibull_pdf(
    time_hours: float,
    scale_eta: float,
    shape_beta: float,
) -> float:
    """Compute the two-parameter Weibull probability density function.

    Uses ``f(t) = (beta / eta) * (t / eta)^(beta - 1)
    * exp(-(t / eta)^beta)``.
    """
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    scale_value = _require_finite_real("scale_eta", scale_eta, allow_zero=False)
    shape_value = _require_finite_real("shape_beta", shape_beta, allow_zero=False)

    if time_value == 0:
        if shape_value < 1:
            return math.inf
        if shape_value == 1:
            return 1.0 / scale_value
        return 0.0

    try:
        log_power = shape_value * (math.log(time_value) - math.log(scale_value))
    except OverflowError:
        return 0.0
    try:
        weibull_power = math.exp(log_power)
    except OverflowError:
        return 0.0

    try:
        log_density = (
            math.log(shape_value)
            - math.log(scale_value)
            + (shape_value - 1)
            * (math.log(time_value) - math.log(scale_value))
            - weibull_power
        )
        return math.exp(log_density)
    except OverflowError:
        return math.inf


def weibull_hazard(
    time_hours: float,
    scale_eta: float,
    shape_beta: float,
) -> float:
    """Compute the two-parameter Weibull hazard rate.

    Uses ``h(t) = (beta / eta) * (t / eta)^(beta - 1)``.
    """
    time_value = _require_finite_real("time_hours", time_hours, allow_zero=True)
    scale_value = _require_finite_real("scale_eta", scale_eta, allow_zero=False)
    shape_value = _require_finite_real("shape_beta", shape_beta, allow_zero=False)

    if time_value == 0:
        if shape_value < 1:
            return math.inf
        if shape_value == 1:
            return 1.0 / scale_value
        return 0.0

    log_hazard = (
        math.log(shape_value)
        - math.log(scale_value)
        + (shape_value - 1)
        * (math.log(time_value) - math.log(scale_value))
    )
    try:
        return math.exp(log_hazard)
    except OverflowError:
        return math.inf
