import pytest

from tools.analysis.aerospace import (
    ideal_jet_thrust_n,
    propulsive_efficiency,
    thrust_power_w,
)


def test_thrust_power():
    assert thrust_power_w(1000.0, 100.0) == pytest.approx(100000.0)


def test_propulsive_efficiency():
    assert propulsive_efficiency(1000.0, 100.0, 300.0) == pytest.approx(0.5)


def test_ideal_jet_thrust():
    assert ideal_jet_thrust_n(50.0, 300.0, 100.0) == pytest.approx(10000.0)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (thrust_power_w, (-1.0, 100.0)),
        (propulsive_efficiency, (1000.0, 0.0, 0.0)),
        (ideal_jet_thrust_n, (50.0, -1.0, 100.0)),
    ],
)
def test_propulsion_functions_reject_invalid_ranges(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (thrust_power_w, ("1000", 100.0)),
        (propulsive_efficiency, (1000.0, float("nan"), 300.0)),
        (ideal_jet_thrust_n, (True, 300.0, 100.0)),
    ],
)
def test_propulsion_functions_reject_invalid_types_or_non_finite(
    function, arguments
):
    with pytest.raises((TypeError, ValueError)):
        function(*arguments)


def test_propulsion_zero_boundaries():
    assert thrust_power_w(0.0, 100.0) == 0.0
    assert ideal_jet_thrust_n(0.0, 300.0, 100.0) == 0.0
