"""Shared numerical validation and stability helpers."""

from __future__ import annotations

import math
from numbers import Real


def require_finite_real(name: str, value: Real) -> float:
    """Return ``value`` as a finite float or raise a descriptive exception."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    try:
        numeric_value = float(value)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    if not math.isfinite(numeric_value):
        raise ValueError(f"{name} must be finite")
    return numeric_value


def require_non_negative(name: str, value: Real) -> float:
    """Return a finite, non-negative float."""
    numeric_value = require_finite_real(name, value)
    if numeric_value < 0.0:
        raise ValueError(f"{name} must be non-negative")
    return numeric_value


def require_positive(name: str, value: Real) -> float:
    """Return a finite, strictly positive float."""
    numeric_value = require_finite_real(name, value)
    if numeric_value <= 0.0:
        raise ValueError(f"{name} must be greater than 0")
    return numeric_value


def safe_ratio(numerator: float, denominator: float) -> float:
    """Compute ``numerator / denominator`` with explicit finite validation."""
    numerator_value = require_finite_real("numerator", numerator)
    denominator_value = require_finite_real("denominator", denominator)
    if denominator_value == 0.0:
        raise ValueError("denominator must not be zero")

    try:
        result = numerator_value / denominator_value
    except OverflowError as error:
        raise ValueError("ratio is outside the finite floating-point range") from error
    if not math.isfinite(result):
        raise ValueError("ratio is outside the finite floating-point range")
    return result


def approximately_equal(
    left: float,
    right: float,
    *,
    relative_tolerance: float = 1e-9,
    absolute_tolerance: float = 1e-12,
) -> bool:
    """Compare finite values using explicit relative and absolute tolerances."""
    left_value = require_finite_real("left", left)
    right_value = require_finite_real("right", right)
    relative = require_finite_real("relative_tolerance", relative_tolerance)
    absolute = require_finite_real("absolute_tolerance", absolute_tolerance)
    if relative < 0.0 or absolute < 0.0:
        raise ValueError("tolerances must be non-negative")

    return math.isclose(
        left_value,
        right_value,
        rel_tol=relative,
        abs_tol=absolute,
    )


def linear_interpolate(
    start: float,
    end: float,
    fraction: float,
) -> float:
    """Linearly interpolate between finite bounds using a bounded fraction."""
    start_value = require_finite_real("start", start)
    end_value = require_finite_real("end", end)
    fraction_value = require_finite_real("fraction", fraction)
    if not 0.0 <= fraction_value <= 1.0:
        raise ValueError("fraction must be between 0 and 1")

    try:
        result = (
            start_value * (1.0 - fraction_value)
            + end_value * fraction_value
        )
    except OverflowError as error:
        raise ValueError(
            "interpolation is outside the finite floating-point range"
        ) from error
    if not math.isfinite(result):
        raise ValueError("interpolation is outside the finite floating-point range")
    return result
