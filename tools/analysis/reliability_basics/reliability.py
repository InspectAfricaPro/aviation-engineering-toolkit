"""
Basic reliability calculations for aviation maintenance research.

WARNING: These are educational / research reference implementations only.
They do not constitute approved maintenance data or airworthiness decisions.
Users must validate any results against official procedures and data.
"""

from typing import List, Optional
import statistics


def mean_time_between_failures(operating_hours: float, number_of_failures: int) -> Optional[float]:
    """
    Calculate Mean Time Between Failures (MTBF).

    MTBF = Total Operating Time / Number of Failures

    Assumptions:
    - Constant failure rate (exponential distribution)
    - Failures are independent
    - Operating hours are accurately recorded

    Limitations:
    - Not suitable for wear-out failure modes without additional modelling
    - Small sample sizes produce high uncertainty
    """
    if number_of_failures <= 0:
        return None
    if operating_hours <= 0:
        raise ValueError("Operating hours must be positive")
    return operating_hours / number_of_failures


def failure_rate(operating_hours: float, number_of_failures: int) -> Optional[float]:
    """
    Failure rate λ = 1 / MTBF (failures per hour).
    """
    mtbf = mean_time_between_failures(operating_hours, number_of_failures)
    if mtbf is None:
        return None
    return 1.0 / mtbf


def basic_availability(mtbf: float, mttr: float) -> float:
    """
    Inherent availability A = MTBF / (MTBF + MTTR)

    MTTR = Mean Time To Repair
    """
    if mtbf <= 0 or mttr < 0:
        raise ValueError("MTBF must be positive and MTTR non-negative")
    return mtbf / (mtbf + mttr)


def summary_stats(values: List[float]) -> dict:
    """Return basic descriptive statistics for a list of measurements."""
    if not values:
        raise ValueError("Empty list provided")
    return {
        "count": len(values),
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "stdev": statistics.stdev(values) if len(values) > 1 else 0.0,
        "min": min(values),
        "max": max(values),
    }
