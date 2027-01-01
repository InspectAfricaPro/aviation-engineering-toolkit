"""Reference Mach-number and speed-of-sound calculations.

These helpers use ideal-gas assumptions and SI units. They are intended for
educational and research use, not operational airspeed determination.
"""

from __future__ import annotations

import math
from numbers import Real

DRY_AIR_SPECIFIC_HEAT_RATIO = 1.4
DRY_AIR_SPECIFIC_GAS_CONSTANT_J_PER_KG_K = 287.05287
SEA_LEVEL_DENSITY_KG_PER_M3 = 1.225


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


def speed_of_sound_m_per_s(temperature_k: float) -> float:
    """Compute ideal-gas speed of sound in metres per second.

    Uses ``a = sqrt(gamma * R * T)`` with ``gamma = 1.4`` and
    ``R = 287.05287 J/(kg K)``.
    """
    temperature = _require_finite_real("temperature_k", temperature_k)
    if temperature <= 0.0:
        raise ValueError("temperature_k must be greater than 0")

    return math.sqrt(
        DRY_AIR_SPECIFIC_HEAT_RATIO
        * DRY_AIR_SPECIFIC_GAS_CONSTANT_J_PER_KG_K
        * temperature
    )


def mach_number(true_airspeed_m_per_s: float, temperature_k: float) -> float:
    """Compute Mach number from true airspeed and static temperature.

    Uses ``M = TAS / a``, where ``a`` is the ideal-gas speed of sound.
    """
    true_airspeed = _require_finite_real(
        "true_airspeed_m_per_s", true_airspeed_m_per_s
    )
    if true_airspeed < 0.0:
        raise ValueError("true_airspeed_m_per_s must be non-negative")

    return true_airspeed / speed_of_sound_m_per_s(temperature_k)


def true_airspeed_from_cas(
    calibrated_airspeed_m_per_s: float,
    density_kg_per_m3: float,
) -> float:
    """Compute TAS from CAS using an incompressible density-ratio relation.

    Uses ``TAS = CAS * sqrt(rho0 / rho)``. This reference relationship assumes
    incompressible flow and does not include compressibility corrections.
    """
    calibrated_airspeed = _require_finite_real(
        "calibrated_airspeed_m_per_s", calibrated_airspeed_m_per_s
    )
    density = _require_finite_real("density_kg_per_m3", density_kg_per_m3)
    if calibrated_airspeed < 0.0:
        raise ValueError("calibrated_airspeed_m_per_s must be non-negative")
    if density <= 0.0:
        raise ValueError("density_kg_per_m3 must be greater than 0")

    return calibrated_airspeed * math.sqrt(
        SEA_LEVEL_DENSITY_KG_PER_M3 / density
    )


def calibrated_airspeed_from_tas(
    true_airspeed_m_per_s: float,
    density_kg_per_m3: float,
) -> float:
    """Compute CAS from TAS using an incompressible density-ratio relation.

    Uses ``CAS = TAS * sqrt(rho / rho0)``.
    """
    true_airspeed = _require_finite_real(
        "true_airspeed_m_per_s", true_airspeed_m_per_s
    )
    density = _require_finite_real("density_kg_per_m3", density_kg_per_m3)
    if true_airspeed < 0.0:
        raise ValueError("true_airspeed_m_per_s must be non-negative")
    if density <= 0.0:
        raise ValueError("density_kg_per_m3 must be greater than 0")

    return true_airspeed * math.sqrt(
        density / SEA_LEVEL_DENSITY_KG_PER_M3
    )
