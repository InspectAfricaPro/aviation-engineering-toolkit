import math

import pytest

from tools.analysis.aerospace import (
    dynamic_pressure_pa,
    isa_density_kg_per_m3,
    isa_pressure_pa,
    isa_temperature_k,
)


def test_sea_level_isa_values():
    assert isa_temperature_k(0.0) == pytest.approx(288.15)
    assert isa_pressure_pa(0.0) == pytest.approx(101325.0)
    assert isa_density_kg_per_m3(0.0) == pytest.approx(1.225)


def test_isa_values_at_11000_metres():
    assert isa_temperature_k(11000.0) == pytest.approx(216.65)
    assert isa_pressure_pa(11000.0) == pytest.approx(22632.0, rel=1e-3)


def test_dynamic_pressure():
    assert dynamic_pressure_pa(1.225, 100.0) == pytest.approx(6125.0)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (isa_temperature_k, (-1.0,)),
        (isa_pressure_pa, (11001.0,)),
        (isa_density_kg_per_m3, (float("nan"),)),
        (dynamic_pressure_pa, (0.0, 100.0)),
        (dynamic_pressure_pa, (1.225, -1.0)),
    ],
)
def test_atmosphere_functions_reject_invalid_values(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (isa_temperature_k, ("0",)),
        (dynamic_pressure_pa, (True, 100.0)),
    ],
)
def test_atmosphere_functions_reject_invalid_types(function, arguments):
    with pytest.raises(TypeError):
        function(*arguments)


def test_atmosphere_functions_are_finite():
    assert math.isfinite(isa_temperature_k(5000.0))
    assert math.isfinite(isa_pressure_pa(5000.0))
    assert math.isfinite(isa_density_kg_per_m3(5000.0))
