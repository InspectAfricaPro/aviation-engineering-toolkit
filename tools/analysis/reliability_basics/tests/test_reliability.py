import pytest
from reliability import mean_time_between_failures, failure_rate, basic_availability, summary_stats


def test_mtbf_normal():
    assert mean_time_between_failures(10000, 5) == 2000.0


def test_mtbf_zero_failures():
    assert mean_time_between_failures(10000, 0) is None


def test_failure_rate():
    assert failure_rate(10000, 5) == 0.0005


def test_availability():
    assert basic_availability(2000, 50) == pytest.approx(0.9756, rel=1e-3)


def test_summary_stats():
    stats = summary_stats([10, 20, 30, 40, 50])
    assert stats["mean"] == 30
    assert stats["count"] == 5
