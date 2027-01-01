"""Backward-compatible reliability functions.

The primary implementations are maintained in metrics.py.
Supports both package imports and standalone module imports.
"""

import math
from numbers import Real
from statistics import mean

try:
    from ...deprecation import warn_deprecated
except ImportError:
    from tools.deprecation import warn_deprecated

try:
    from .metrics import (
        failure_rate_per_hour,
        inherent_availability,
        mtbf_hours,
    )
except ImportError:
    from metrics import (
        failure_rate_per_hour,
        inherent_availability,
        mtbf_hours,
    )


def mean_time_between_failures(operating_hours, number_of_failures):
    """Return legacy MTBF behavior, including ``None`` for zero failures.

    This compatibility wrapper preserves the historical return value for zero
    failures. New code should prefer :func:`mtbf_hours`, which raises
    ``ValueError`` when an MTBF cannot be computed.
    """
    warn_deprecated(
        "mean_time_between_failures",
        "mtbf_hours",
        "a future major release",
    )
    if isinstance(operating_hours, bool) or not isinstance(operating_hours, Real):
        raise TypeError("operating_hours must be a real number")
    try:
        operating_hours_value = float(operating_hours)
    except OverflowError as error:
        raise ValueError("operating_hours must be finite") from error
    if not math.isfinite(operating_hours_value):
        raise ValueError("operating_hours must be finite")
    if isinstance(number_of_failures, bool) or not isinstance(number_of_failures, int):
        raise TypeError("number_of_failures must be an integer")

    if number_of_failures == 0:
        if operating_hours <= 0:
            raise ValueError("operating_hours must be greater than 0")
        return None

    return mtbf_hours(operating_hours, number_of_failures)


def failure_rate(operating_hours, number_of_failures):
    """Return failures per operating hour using the legacy API."""
    warn_deprecated(
        "failure_rate",
        "failure_rate_per_hour",
        "a future major release",
    )
    return failure_rate_per_hour(operating_hours, number_of_failures)


def basic_availability(mtbf, mttr):
    """Return inherent availability using the legacy API."""
    warn_deprecated(
        "basic_availability",
        "inherent_availability",
        "a future major release",
    )
    return inherent_availability(mtbf, mttr)


def summary_stats(values):
    """Return count, mean, minimum, and maximum for real numeric values.

    Raises:
        TypeError: If an item is not a real number.
        ValueError: If ``values`` is empty or contains a non-finite number.
    """
    warn_deprecated(
        "summary_stats",
        "dedicated numerical statistics helpers",
        "a future major release",
    )
    values = tuple(values)
    if not values:
        raise ValueError("values must not be empty")

    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("values must contain only real numbers")
        try:
            finite_value = float(value)
        except OverflowError as error:
            raise ValueError("values must contain only finite numbers") from error
        if not math.isfinite(finite_value):
            raise ValueError("values must contain only finite numbers")

    return {
        "count": len(values),
        "mean": mean(values),
        "min": min(values),
        "max": max(values),
    }
