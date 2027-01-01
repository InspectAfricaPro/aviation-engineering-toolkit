import math

import pytest

from tools.analysis.aerospace import (
    level_flight_lift_required,
    load_factor_from_bank_angle,
    turn_radius_m,
    turn_rate_rad_per_s,
)


def test_level_flight_lift_required():
    assert level_flight_lift_required(30000.0) == 30000.0


def test_load_factor_at_60_degree_bank():
    assert load_factor_from_bank_angle(60.0) == pytest.approx(2.0)


def test_turn_radius_and_rate_reference_case():
    radius = turn_radius_m(100.0, 45.0)
    rate = turn_rate_rad_per_s(100.0, 45.0)

    assert radius == pytest.approx(10000.0 / 9.80665)
    assert radius * rate == pytest.approx(100.0)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (level_flight_lift_required, (-1.0,)),
        (load_factor_from_bank_angle, (90.0,)),
        (turn_radius_m, (100.0, 0.0)),
        (turn_rate_rad_per_s, (0.0, 45.0)),
    ],
)
def test_flight_mechanics_reject_invalid_ranges(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (level_flight_lift_required, ("30000",)),
        (load_factor_from_bank_angle, (float("nan"),)),
        (turn_radius_m, (True, 45.0)),
    ],
)
def test_flight_mechanics_reject_invalid_types_or_non_finite(function, arguments):
    with pytest.raises((TypeError, ValueError)):
        function(*arguments)


def test_flight_mechanics_results_are_finite():
    assert math.isfinite(turn_radius_m(50.0, 30.0))
    assert math.isfinite(turn_rate_rad_per_s(50.0, 30.0))
