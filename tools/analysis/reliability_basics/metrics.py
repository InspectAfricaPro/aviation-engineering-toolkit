"""Basic reliability engineering calculations for educational reference.

Assumptions:
- Constant failure-rate (exponential) model applies only when hazard rate is constant.
- All time inputs must use consistent units (for example, flight hours).
- No regulatory airworthiness or maintenance approval is implied.
"""

from __future__ import annotations

import math


def mtbf_hours(operating_hours: float, failures: int) -> float:
    """Compute Mean Time Between Failures (MTBF)."""
    if operating_hours <= 0:
        raise ValueError("operating_hours must be greater than 0")
    if failures <= 0:
        raise ValueError("failures must be greater than 0")
    return operating_hours / failures


def failure_rate_per_hour(operating_hours: float, failures: int) -> float:
    """Compute constant failure rate lambda (failures per operating hour)."""
    return failures / mtbf_hours(operating_hours, failures) if failures > 0 else _zero_rate(operating_hours)


def _zero_rate(operating_hours: float) -> float:
    if operating_hours <= 0:
        raise ValueError("operating_hours must be greater than 0")
    return 0.0


def exponential_reliability(time_hours: float, failure_rate: float) -> float:
    """Compute R(t) = exp(-lambda * t) for constant failure rate lambda."""
    if time_hours < 0:
        raise ValueError("time_hours must be non-negative")
    if failure_rate < 0:
        raise ValueError("failure_rate must be non-negative")
    return math.exp(-failure_rate * time_hours)


def inherent_availability(mtbm_hours: float, mttr_hours: float) -> float:
    """Compute inherent availability Ai = MTBM / (MTBM + MTTR)."""
    if mtbm_hours <= 0:
        raise ValueError("mtbm_hours must be greater than 0")
    if mttr_hours < 0:
        raise ValueError("mttr_hours must be non-negative")
    return mtbm_hours / (mtbm_hours + mttr_hours)


def weibull_reliability(time_hours: float, scale_eta: float, shape_beta: float) -> float:
    """Compute 2-parameter Weibull reliability R(t) = exp(-(t / eta)^beta)."""
    if time_hours < 0:
        raise ValueError("time_hours must be non-negative")
    if scale_eta <= 0:
        raise ValueError("scale_eta must be greater than 0")
    if shape_beta <= 0:
        raise ValueError("shape_beta must be greater than 0")
    return math.exp(-((time_hours / scale_eta) ** shape_beta))
