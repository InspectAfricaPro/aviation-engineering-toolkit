import math

import pytest

from tools.analysis.aerospace import (
    calibrated_airspeed_from_tas,
    mach_number,
    speed_of_sound_m_per_s,
    true_airspeed_from_cas,
)


def test_speed_of_sound_at_sea_level_temperature():
    assert speed_of_sound_m_per_s(288.15) == pytest.approx(340.294, rel=1e-3)


def test_mach_number():
    assert mach_number(340.294, 288.15) == pytest.approx(1.0)


def test_zero_airspeed_has_zero_mach_number():
    assert mach_number(0.0, 288.15) == 0.0


def test_cas_tas_density_ratio_relationship():
    cas = 100.0
    density = 0.6125
    tas = true_airspeed_from_cas(cas, density)

    assert tas == pytest.approx(141.4213562373095)
    assert calibrated_airspeed_from_tas(tas, density) == pytest.approx(cas)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (speed_of_sound_m_per_s, (0.0,)),
        (speed_of_sound_m_per_s, (float("nan"),)),
        (mach_number, (-1.0, 288.15)),
        (mach_number, (100.0, 0.0)),
        (true_airspeed_from_cas, (100.0, 0.0)),
        (calibrated_airspeed_from_tas, (-1.0, 1.225)),
    ],
)
def test_airspeed_functions_reject_invalid_values(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


def test_airspeed_functions_reject_invalid_types():
    with pytest.raises(TypeError):
        speed_of_sound_m_per_s("288")
    with pytest.raises(TypeError):
        mach_number(True, 288.15)
    with pytest.raises(TypeError):
        true_airspeed_from_cas("100", 1.225)


def test_airspeed_functions_are_finite():
    assert math.isfinite(speed_of_sound_m_per_s(216.65))
    assert math.isfinite(mach_number(250.0, 216.65))
