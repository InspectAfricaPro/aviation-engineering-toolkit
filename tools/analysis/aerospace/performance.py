"""Reference aerodynamic-performance calculations.

These helpers use steady-state reference equations and SI units. They require
explicit coefficients and do not establish aircraft performance or operational
flight capability.
"""

from __future__ import annotations

from ..numerics import require_finite_real, require_non_negative, require_positive


def wing_loading(weight_n: float, wing_area_m2: float) -> float:
    """Compute wing loading in newtons per square metre.

    Uses ``W/S = weight_n / wing_area_m2``.
    """
    weight = require_non_negative("weight_n", weight_n)
    area = require_positive("wing_area_m2", wing_area_m2)

    return weight / area


def power_to_weight(power_w: float, weight_n: float) -> float:
    """Compute power-to-weight ratio in watts per newton.

    Uses ``P/W = power_w / weight_n``.
    """
    power = require_non_negative("power_w", power_w)
    weight = require_positive("weight_n", weight_n)

    return power / weight


def lift_force_n(
    lift_coefficient: float,
    dynamic_pressure_pa: float,
    wing_area_m2: float,
) -> float:
    """Compute lift force using ``L = CL * q * S``."""
    coefficient = require_finite_real("lift_coefficient", lift_coefficient)
    pressure = require_non_negative("dynamic_pressure_pa", dynamic_pressure_pa)
    area = require_positive("wing_area_m2", wing_area_m2)

    return coefficient * pressure * area


def drag_force_n(
    drag_coefficient: float,
    dynamic_pressure_pa: float,
    reference_area_m2: float,
) -> float:
    """Compute drag force using ``D = CD * q * A``."""
    coefficient = require_finite_real("drag_coefficient", drag_coefficient)
    pressure = require_non_negative("dynamic_pressure_pa", dynamic_pressure_pa)
    area = require_positive("reference_area_m2", reference_area_m2)

    return coefficient * pressure * area
