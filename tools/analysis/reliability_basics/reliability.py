"""Backward-compatible reliability functions.

The primary implementations are maintained in metrics.py.
Supports both package imports and standalone module imports.
"""

from statistics import mean

try:
    from .metrics import (
        mtbf_hours,
        failure_rate_per_hour,
        inherent_availability,
    )
except ImportError:
    from metrics import (
        mtbf_hours,
        failure_rate_per_hour,
        inherent_availability,
    )


def mean_time_between_failures(operating_hours, number_of_failures):
    """Return MTBF, or None when there are no failures."""
    if operating_hours <= 0:
        raise ValueError("operating_hours must be greater than 0")

    if number_of_failures < 0:
        raise ValueError("number_of_failures must be non-negative")

    if number_of_failures == 0:
        return None

    return mtbf_hours(operating_hours, number_of_failures)


def failure_rate(operating_hours, number_of_failures):
    """Return failures per operating hour."""
    return failure_rate_per_hour(operating_hours, number_of_failures)


def basic_availability(mtbf, mttr):
    """Return inherent availability."""
    return inherent_availability(mtbf, mttr)


def summary_stats(values):
    """Return basic descriptive statistics."""
    if not values:
        raise ValueError("values must not be empty")

    return {
        "count": len(values),
        "mean": mean(values),
        "min": min(values),
        "max": max(values),
    }
