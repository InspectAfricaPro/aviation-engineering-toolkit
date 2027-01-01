import math

import pytest

from tools.analysis.maintenance import (
    interval_remaining,
    interval_utilization,
    projected_utilization,
)


def test_interval_utilization():
    assert interval_utilization(750.0, 1000.0) == pytest.approx(0.75)


def test_interval_remaining():
    assert interval_remaining(1000.0, 750.0) == pytest.approx(250.0)
    assert interval_remaining(1000.0, 1100.0) == pytest.approx(-100.0)


def test_projected_utilization():
    assert projected_utilization(750.0, 1000.0, 100.0) == pytest.approx(0.85)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (interval_utilization, (float("nan"), 1000.0)),
        (interval_utilization, (100.0, 0.0)),
        (interval_remaining, (1000.0, float("inf"))),
        (projected_utilization, (100.0, 1000.0, float("-inf"))),
    ],
)
def test_maintenance_functions_reject_non_finite_and_invalid_values(
    function, arguments
):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (interval_utilization, (True, 1000.0)),
        (interval_remaining, (1000.0, "100")),
        (projected_utilization, (100.0, 1000.0, False)),
    ],
)
def test_maintenance_functions_reject_invalid_types(function, arguments):
    with pytest.raises(TypeError):
        function(*arguments)


def test_maintenance_functions_handle_zero_usage():
    assert interval_utilization(0.0, 1000.0) == 0.0
    assert interval_remaining(1000.0, 0.0) == 1000.0
    assert projected_utilization(0.0, 1000.0, 0.0) == 0.0


def test_maintenance_utilization_is_stable_at_extreme_values():
    result = interval_utilization(
        float.fromhex("0x1.0p1023"),
        float.fromhex("0x1.0p1023"),
    )
    assert math.isfinite(result)
    assert result == 1.0
