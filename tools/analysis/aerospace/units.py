"""Unit conversion helpers for common aerospace quantities.

Conversions are reference utilities and do not establish approved aircraft
measurement systems or operational procedures.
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


def _convert_linear(
    value: float,
    from_unit: str,
    to_unit: str,
    factors: dict[str, float],
    quantity: str,
) -> float:
    numeric_value = _require_finite_real("value", value)
    if from_unit not in factors:
        raise ValueError(f"unsupported {quantity} source unit: {from_unit}")
    if to_unit not in factors:
        raise ValueError(f"unsupported {quantity} target unit: {to_unit}")
    return numeric_value * factors[from_unit] / factors[to_unit]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert length between metres, feet, nautical miles, and kilometres."""
    factors = {
        "m": 1.0,
        "km": 1000.0,
        "ft": 0.3048,
        "nmi": 1852.0,
    }
    return _convert_linear(value, from_unit, to_unit, factors, "length")


def convert_speed(value: float, from_unit: str, to_unit: str) -> float:
    """Convert speed between metres/second, knots, and kilometres/hour."""
    factors = {
        "m/s": 1.0,
        "km/h": 1000.0 / 3600.0,
        "kn": 1852.0 / 3600.0,
    }
    return _convert_linear(value, from_unit, to_unit, factors, "speed")


def convert_pressure(value: float, from_unit: str, to_unit: str) -> float:
    """Convert pressure between pascals, kilopascals, and psi."""
    factors = {
        "Pa": 1.0,
        "kPa": 1000.0,
        "psi": 6894.757293168,
    }
    return _convert_linear(value, from_unit, to_unit, factors, "pressure")


def convert_time(value: float, from_unit: str, to_unit: str) -> float:
    """Convert time between seconds, minutes, hours, and days."""
    factors = {
        "s": 1.0,
        "min": 60.0,
        "h": 3600.0,
        "day": 86400.0,
    }
    return _convert_linear(value, from_unit, to_unit, factors, "time")


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between Kelvin, Celsius, and Fahrenheit."""
    numeric_value = _require_finite_real("value", value)

    temperatures = {"K", "C", "F"}
    if from_unit not in temperatures:
        raise ValueError(f"unsupported temperature source unit: {from_unit}")
    if to_unit not in temperatures:
        raise ValueError(f"unsupported temperature target unit: {to_unit}")

    if from_unit == "C":
        kelvin = numeric_value + 273.15
    elif from_unit == "F":
        kelvin = (numeric_value - 32.0) * (5.0 / 9.0) + 273.15
    else:
        kelvin = numeric_value

    if to_unit == "C":
        return kelvin - 273.15
    if to_unit == "F":
        return (kelvin - 273.15) * (9.0 / 5.0) + 32.0
    return kelvin
