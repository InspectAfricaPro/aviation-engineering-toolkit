"""Tests for the backward-compatible reliability interface."""

import pytest

from tools.analysis.reliability_basics import mtbf_hours, weibull_reliability
from tools.analysis.reliability_basics.reliability import (
    basic_availability,
    failure_rate,
    mean_time_between_failures,
    summary_stats,
)


def test_mean_time_between_failures():
    assert mean_time_between_failures(1000, 10) == 100


def test_mean_time_between_failures_with_zero_failures():
    assert mean_time_between_failures(1000, 0) is None


def test_mean_time_between_failures_rejects_invalid_hours():
    with pytest.raises(ValueError):
        mean_time_between_failures(0, 10)


def test_mean_time_between_failures_rejects_negative_failures():
    with pytest.raises(ValueError):
        mean_time_between_failures(1000, -1)


def test_failure_rate():
    assert failure_rate(1000, 10) == 0.01


def test_basic_availability():
    assert basic_availability(900, 100) == pytest.approx(0.9)


def test_summary_stats():
    result = summary_stats([10, 20, 30])

    assert result == {
        "count": 3,
        "mean": 20,
        "min": 10,
        "max": 30,
    }


def test_summary_stats_rejects_empty_values():
    with pytest.raises(ValueError):
        summary_stats([])


def test_invalid_numeric_types_are_rejected():
    with pytest.raises(TypeError):
        mean_time_between_failures(1000, True)
    with pytest.raises(TypeError):
        summary_stats(["10", "20"])


def test_package_exports_are_importable():
    assert mtbf_hours(100.0, 2) == 50.0
    assert weibull_reliability(0.0, 10.0, 2.0) == 1.0


def test_non_finite_values_are_rejected():
    with pytest.raises(ValueError):
        mean_time_between_failures(float("nan"), 10)
    with pytest.raises(ValueError):
        summary_stats([10.0, float("inf")])
