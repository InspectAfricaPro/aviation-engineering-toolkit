"""Reference standard-atmosphere calculations.

This module implements the tropospheric section of the International Standard
Atmosphere using SI units. It is for reference and education only, not flight
planning or operational atmospheric decision-making.
"""

from __future__ import annotations

import math
from numbers import Real

SEA_LEVEL_TEMPERATURE_K = 288.15
SEA_LEVEL_PRESSURE_PA = 101325.0
TROPOSPHERIC_LAPSE_RATE_K_PER_M = 0.0065
TROPOSPHERE_TOP_M = 11000.0
DRY_AIR_SPECIFIC_GAS_CONSTANT_J_PER_KG_K = 287.05287
GRAVITY_M_PER_S2 = 9.80665
EXPONENT = GRAVITY_M_PER_S2 / (
    DRY_AIR_SPECIFIC_GAS_CONSTANT_J_PER_KG_K
    * TROPOSPHERIC_LAPSE_RATE_K_PER_M
)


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


def isa_temperature_k(altitude_m: float) -> float:
    """Compute ISA temperature in kelvin for a tropospheric altitude.

    Uses ``T = T0 - L h`` with ``T0 = 288.15 K`` and
    ``L = 0.0065 K/m``.
    """
    altitude = _require_finite_real("altitude_m", altitude_m)
    if altitude < 0.0 or altitude > TROPOSPHERE_TOP_M:
        raise ValueError("altitude_m must be between 0 and 11000 m")

    return SEA_LEVEL_TEMPERATURE_K - TROPOSPHERIC_LAPSE_RATE_K_PER_M * altitude


def isa_pressure_pa(altitude_m: float) -> float:
    """Compute ISA pressure in pascals for a tropospheric altitude.

    Uses ``p = p0 * (T / T0)^EXPONENT`` for a constant lapse rate.
    """
    altitude = _require_finite_real("altitude_m", altitude_m)
    if altitude < 0.0 or altitude > TROPOSPHERE_TOP_M:
        raise ValueError("altitude_m must be between 0 and 11000 m")

    temperature_ratio = isa_temperature_k(altitude) / SEA_LEVEL_TEMPERATURE_K
    return SEA_LEVEL_PRESSURE_PA * temperature_ratio**EXPONENT


def isa_density_kg_per_m3(altitude_m: float) -> float:
    """Compute ISA dry-air density in kilograms per cubic metre.

    Uses ``rho = p / (R T)`` with the dry-air gas constant
    ``287.05287 J/(kg K)``.
    """
    altitude = _require_finite_real("altitude_m", altitude_m)
    if altitude < 0.0 or altitude > TROPOSPHERE_TOP_M:
        raise ValueError("altitude_m must be between 0 and 11000 m")

    pressure = isa_pressure_pa(altitude)
    temperature = isa_temperature_k(altitude)
    return pressure / (DRY_AIR_SPECIFIC_GAS_CONSTANT_J_PER_KG_K * temperature)


def dynamic_pressure_pa(density_kg_per_m3: float, speed_m_per_s: float) -> float:
    """Compute incompressible dynamic pressure in pascals.

    Uses ``q = 0.5 * rho * V^2``. The supplied speed is a reference speed
    magnitude and the density must be positive.
    """
    density = _require_finite_real("density_kg_per_m3", density_kg_per_m3)
    speed = _require_finite_real("speed_m_per_s", speed_m_per_s)
    if density <= 0.0:
        raise ValueError("density_kg_per_m3 must be greater than 0")
    if speed < 0.0:
        raise ValueError("speed_m_per_s must be non-negative")

    return 0.5 * density * speed**2
