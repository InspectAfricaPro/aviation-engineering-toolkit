"""Reference propulsion fundamentals.

These idealized steady-flow calculations use SI units and are intended for
education and research. They do not establish engine or aircraft performance.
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


def thrust_power_w(thrust_n: float, velocity_m_per_s: float) -> float:
    """Compute thrust power using ``P = F * V``."""
    thrust = _require_finite_real("thrust_n", thrust_n)
    velocity = _require_finite_real("velocity_m_per_s", velocity_m_per_s)
    if thrust < 0.0:
        raise ValueError("thrust_n must be non-negative")
    if velocity < 0.0:
        raise ValueError("velocity_m_per_s must be non-negative")

    return thrust * velocity


def propulsive_efficiency(
    thrust_n: float,
    aircraft_velocity_m_per_s: float,
    jet_velocity_m_per_s: float,
) -> float:
    """Compute ideal propulsive efficiency for a simple jet-flow model.

    Uses ``eta_p = 2 * V0 / (V0 + Vj)``. Both velocities are magnitudes in
    metres per second.
    """
    thrust = _require_finite_real("thrust_n", thrust_n)
    aircraft_velocity = _require_finite_real(
        "aircraft_velocity_m_per_s", aircraft_velocity_m_per_s
    )
    jet_velocity = _require_finite_real(
        "jet_velocity_m_per_s", jet_velocity_m_per_s
    )
    if thrust < 0.0:
        raise ValueError("thrust_n must be non-negative")
    if aircraft_velocity < 0.0:
        raise ValueError("aircraft_velocity_m_per_s must be non-negative")
    if jet_velocity < 0.0:
        raise ValueError("jet_velocity_m_per_s must be non-negative")
    if aircraft_velocity + jet_velocity == 0.0:
        raise ValueError("aircraft and jet velocities cannot both be zero")

    return 2.0 * aircraft_velocity / (aircraft_velocity + jet_velocity)


def ideal_jet_thrust_n(
    mass_flow_kg_per_s: float,
    exhaust_velocity_m_per_s: float,
    inlet_velocity_m_per_s: float,
) -> float:
    """Compute ideal momentum thrust using ``F = mdot * (Vj - V0)``."""
    mass_flow = _require_finite_real("mass_flow_kg_per_s", mass_flow_kg_per_s)
    exhaust_velocity = _require_finite_real(
        "exhaust_velocity_m_per_s", exhaust_velocity_m_per_s
    )
    inlet_velocity = _require_finite_real(
        "inlet_velocity_m_per_s", inlet_velocity_m_per_s
    )
    if mass_flow < 0.0:
        raise ValueError("mass_flow_kg_per_s must be non-negative")
    if exhaust_velocity < 0.0:
        raise ValueError("exhaust_velocity_m_per_s must be non-negative")
    if inlet_velocity < 0.0:
        raise ValueError("inlet_velocity_m_per_s must be non-negative")

    return mass_flow * (exhaust_velocity - inlet_velocity)
