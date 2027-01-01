"""Reference aerodynamic-performance calculations.

These helpers use steady-state reference equations and SI units. They require
explicit coefficients and do not establish aircraft performance or operational
flight capability.
"""

from __future__ import annotations

import math
from numbers import Real


def _require_finite_real(name: str, value: Real) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    try:
        numeric_value = float(value)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    if not math.isfinite(numeric_value):
        raise ValueError(f"{name} must be finite")
    return numeric_value


def wing_loading(weight_n: float, wing_area_m2: float) -> float:
    """Compute wing loading in newtons per square metre.

    Uses ``W/S = weight_n / wing_area_m2``.
    """
    weight = _require_finite_real("weight_n", weight_n)
    area = _require_finite_real("wing_area_m2", wing_area_m2)
    if weight < 0.0:
        raise ValueError("weight_n must be non-negative")
    if area <= 0.0:
        raise ValueError("wing_area_m2 must be greater than 0")

    return weight / area


def power_to_weight(power_w: float, weight_n: float) -> float:
    """Compute power-to-weight ratio in watts per newton.

    Uses ``P/W = power_w / weight_n``.
    """
    power = _require_finite_real("power_w", power_w)
    weight = _require_finite_real("weight_n", weight_n)
    if power < 0.0:
        raise ValueError("power_w must be non-negative")
    if weight <= 0.0:
        raise ValueError("weight_n must be greater than 0")

    return power / weight


def lift_force_n(
    lift_coefficient: float,
    dynamic_pressure_pa: float,
    wing_area_m2: float,
) -> float:
    """Compute lift force using ``L = CL * q * S``."""
    coefficient = _require_finite_real("lift_coefficient", lift_coefficient)
    pressure = _require_finite_real("dynamic_pressure_pa", dynamic_pressure_pa)
    area = _require_finite_real("wing_area_m2", wing_area_m2)
    if pressure < 0.0:
        raise ValueError("dynamic_pressure_pa must be non-negative")
    if area <= 0.0:
        raise ValueError("wing_area_m2 must be greater than 0")

    return coefficient * pressure * area


def drag_force_n(
    drag_coefficient: float,
    dynamic_pressure_pa: float,
    reference_area_m2: float,
) -> float:
    """Compute drag force using ``D = CD * q * A``."""
    coefficient = _require_finite_real("drag_coefficient", drag_coefficient)
    pressure = _require_finite_real("dynamic_pressure_pa", dynamic_pressure_pa)
    area = _require_finite_real("reference_area_m2", reference_area_m2)
    if pressure < 0.0:
        raise ValueError("dynamic_pressure_pa must be non-negative")
    if area <= 0.0:
        raise ValueError("reference_area_m2 must be greater than 0")

    return coefficient * pressure * area
