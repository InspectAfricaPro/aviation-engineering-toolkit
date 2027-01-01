import math

import pytest

from tools.analysis.aerospace import (
    convert_length,
    convert_pressure,
    convert_speed,
    convert_temperature,
    convert_time,
)


@pytest.mark.parametrize(
    ("converter", "value", "from_unit", "to_unit", "expected"),
    [
        (convert_length, 1.0, "m", "ft", 3.280839895013123),
        (convert_length, 1.0, "nmi", "m", 1852.0),
        (convert_speed, 1.0, "kn", "m/s", 1852.0 / 3600.0),
        (convert_pressure, 1.0, "psi", "Pa", 6894.757293168),
        (convert_time, 1.0, "h", "min", 60.0),
    ],
)
def test_linear_unit_conversions(converter, value, from_unit, to_unit, expected):
    assert converter(value, from_unit, to_unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("value", "from_unit", "to_unit", "expected"),
    [
        (0.0, "C", "K", 273.15),
        (32.0, "F", "C", 0.0),
        (273.15, "K", "C", 0.0),
        (100.0, "C", "F", 212.0),
    ],
)
def test_temperature_conversions(value, from_unit, to_unit, expected):
    assert convert_temperature(value, from_unit, to_unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("converter", "from_unit", "to_unit"),
    [
        (convert_length, "m", "yard"),
        (convert_speed, "mph", "kn"),
        (convert_pressure, "Pa", "bar"),
        (convert_time, "h", "week"),
    ],
)
def test_unsupported_units(converter, from_unit, to_unit):
    with pytest.raises(ValueError, match="unsupported"):
        converter(1.0, from_unit, to_unit)


@pytest.mark.parametrize(
    ("converter", "arguments"),
    [
        (convert_length, (float("nan"), "m", "ft")),
        (convert_speed, (float("inf"), "kn", "m/s")),
        (convert_pressure, (float("-inf"), "Pa", "kPa")),
        (convert_time, (True, "h", "min")),
        (convert_temperature, ("20", "C", "K")),
    ],
)
def test_unit_converters_reject_invalid_values(converter, arguments):
    with pytest.raises((TypeError, ValueError)):
        converter(*arguments)


def test_unit_conversions_round_trip():
    converted = convert_length(1234.5, "nmi", "m")
    assert convert_length(converted, "m", "nmi") == pytest.approx(1234.5)


def test_temperature_conversion_is_finite():
    assert math.isfinite(convert_temperature(-40.0, "C", "F"))
