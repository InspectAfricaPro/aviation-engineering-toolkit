import pytest

from tools.analysis.aerospace import (
    drag_force_n,
    lift_force_n,
    power_to_weight,
    wing_loading,
)


def test_wing_loading():
    assert wing_loading(30000.0, 30.0) == pytest.approx(1000.0)


def test_power_to_weight():
    assert power_to_weight(300000.0, 30000.0) == pytest.approx(10.0)


def test_lift_and_drag_force():
    assert lift_force_n(0.5, 1000.0, 20.0) == pytest.approx(10000.0)
    assert drag_force_n(0.05, 1000.0, 20.0) == pytest.approx(1000.0)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (wing_loading, (30000.0, 0.0)),
        (power_to_weight, (300000.0, 0.0)),
        (lift_force_n, (0.5, -1.0, 20.0)),
        (drag_force_n, (0.05, 1000.0, 0.0)),
    ],
)
def test_performance_functions_reject_invalid_ranges(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (wing_loading, ("30000", 30.0)),
        (power_to_weight, (True, 30000.0)),
        (lift_force_n, (0.5, float("nan"), 20.0)),
        (drag_force_n, (0.05, 1000.0, "20")),
    ],
)
def test_performance_functions_reject_invalid_types_or_non_finite(
    function, arguments
):
    with pytest.raises((TypeError, ValueError)):
        function(*arguments)
