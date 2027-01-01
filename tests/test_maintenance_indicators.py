import math

import pytest

from tools.analysis.maintenance import (
    maintenance_completion_rate,
    mean_time_to_repair,
    utilization_ratio,
)


def test_mean_time_to_repair():
    assert mean_time_to_repair(36.0, 3) == pytest.approx(12.0)


def test_maintenance_completion_rate():
    assert maintenance_completion_rate(18, 20) == pytest.approx(0.9)


def test_utilization_ratio():
    assert utilization_ratio(110.0, 100.0) == pytest.approx(1.1)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (mean_time_to_repair, (36.0, 0)),
        (maintenance_completion_rate, (3, 0)),
        (maintenance_completion_rate, (21, 20)),
        (utilization_ratio, (100.0, 0.0)),
    ],
)
def test_maintenance_indicators_reject_invalid_ranges(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (mean_time_to_repair, (float("nan"), 3)),
        (maintenance_completion_rate, (float("inf"), 20)),
        (utilization_ratio, (100.0, float("-inf"))),
    ],
)
def test_maintenance_indicators_reject_non_finite_values(function, arguments):
    with pytest.raises((TypeError, ValueError)):
        function(*arguments)


def test_maintenance_indicators_reject_invalid_types():
    with pytest.raises(TypeError):
        mean_time_to_repair(36.0, 3.5)
    with pytest.raises(TypeError):
        maintenance_completion_rate(True, 20)
    with pytest.raises(TypeError):
        utilization_ratio("100", 100.0)


def test_maintenance_indicators_handle_boundaries():
    assert mean_time_to_repair(0.0, 1) == 0.0
    assert maintenance_completion_rate(0, 20) == 0.0
    assert utilization_ratio(0.0, 100.0) == 0.0


def test_utilization_ratio_handles_extreme_values():
    result = utilization_ratio(
        float.fromhex("0x1.0p1023"),
        float.fromhex("0x1.0p1023"),
    )
    assert math.isfinite(result)
    assert result == 1.0
