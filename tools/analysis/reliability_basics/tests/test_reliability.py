"""Tests for the backward-compatible reliability interface."""

import pytest

from tools.analysis.reliability_basics.reliability import (
    mean_time_between_failures,
    failure_rate,
    basic_availability,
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
