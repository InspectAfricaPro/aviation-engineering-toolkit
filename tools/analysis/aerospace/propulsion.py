"""Reference propulsion fundamentals.

These idealized steady-flow calculations use SI units and are intended for
education and research. They do not establish engine or aircraft performance.
"""

from __future__ import annotations

from ..numerics import require_non_negative


def thrust_power_w(thrust_n: float, velocity_m_per_s: float) -> float:
    """Compute thrust power using ``P = F * V``."""
    thrust = require_non_negative("thrust_n", thrust_n)
    velocity = require_non_negative("velocity_m_per_s", velocity_m_per_s)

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
    require_non_negative("thrust_n", thrust_n)
    aircraft_velocity = require_non_negative(
        "aircraft_velocity_m_per_s", aircraft_velocity_m_per_s
    )
    jet_velocity = require_non_negative(
        "jet_velocity_m_per_s", jet_velocity_m_per_s
    )
    if aircraft_velocity + jet_velocity == 0.0:
        raise ValueError("aircraft and jet velocities cannot both be zero")

    return 2.0 * aircraft_velocity / (aircraft_velocity + jet_velocity)


def ideal_jet_thrust_n(
    mass_flow_kg_per_s: float,
    exhaust_velocity_m_per_s: float,
    inlet_velocity_m_per_s: float,
) -> float:
    """Compute ideal momentum thrust using ``F = mdot * (Vj - V0)``."""
    mass_flow = require_non_negative("mass_flow_kg_per_s", mass_flow_kg_per_s)
    exhaust_velocity = require_non_negative(
        "exhaust_velocity_m_per_s", exhaust_velocity_m_per_s
    )
    inlet_velocity = require_non_negative(
        "inlet_velocity_m_per_s", inlet_velocity_m_per_s
    )

    return mass_flow * (exhaust_velocity - inlet_velocity)
