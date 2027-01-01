"""Reference steady-state flight-mechanics calculations.

These point-mass formulas use SI units and simplified assumptions. They are
for education and research, not operational maneuver planning or flight guidance.
"""

from __future__ import annotations

import math

from ..numerics import require_finite_real, require_non_negative

GRAVITY_M_PER_S2 = 9.80665


def level_flight_lift_required(weight_n: float) -> float:
    """Compute lift required for steady, level, unaccelerated flight.

    Uses ``L = W``. Weight is supplied in newtons.
    """
    return require_non_negative("weight_n", weight_n)


def load_factor_from_bank_angle(bank_angle_deg: float) -> float:
    """Compute load factor for a coordinated level turn.

    Uses ``n = 1 / cos(phi)`` for a bank angle ``phi`` in degrees.
    """
    bank_angle = require_finite_real("bank_angle_deg", bank_angle_deg)
    if not -90.0 < bank_angle < 90.0:
        raise ValueError("bank_angle_deg must be between -90 and 90 degrees")

    return 1.0 / math.cos(math.radians(bank_angle))


def turn_radius_m(true_airspeed_m_per_s: float, bank_angle_deg: float) -> float:
    """Compute coordinated-level-turn radius in metres.

    Uses ``R = V^2 / (g * tan(phi))`` for positive speed and bank magnitude.
    """
    true_airspeed = require_non_negative(
        "true_airspeed_m_per_s", true_airspeed_m_per_s
    )
    bank_angle = require_finite_real("bank_angle_deg", bank_angle_deg)
    if not 0.0 < abs(bank_angle) < 90.0:
        raise ValueError("bank_angle_deg magnitude must be between 0 and 90")

    return true_airspeed**2 / (
        GRAVITY_M_PER_S2 * abs(math.tan(math.radians(bank_angle)))
    )


def turn_rate_rad_per_s(
    true_airspeed_m_per_s: float,
    bank_angle_deg: float,
) -> float:
    """Compute coordinated-level-turn rate in radians per second.

    Uses ``omega = g * tan(phi) / V``.
    """
    true_airspeed = require_finite_real(
        "true_airspeed_m_per_s", true_airspeed_m_per_s
    )
    bank_angle = require_finite_real("bank_angle_deg", bank_angle_deg)
    if true_airspeed <= 0.0:
        raise ValueError("true_airspeed_m_per_s must be greater than 0")
    if not 0.0 < abs(bank_angle) < 90.0:
        raise ValueError("bank_angle_deg magnitude must be between 0 and 90")

    return GRAVITY_M_PER_S2 * abs(
        math.tan(math.radians(bank_angle))
    ) / true_airspeed
