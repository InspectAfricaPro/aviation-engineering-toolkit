import math
import pytest

from tools.analysis.reliability_basics.metrics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_reliability,
)


def test_mtbf_and_failure_rate():
    mtbf = mtbf_hours(10000.0, 4)
    assert mtbf == 2500.0
    assert math.isclose(failure_rate_per_hour(10000.0, 4), 0.0004)


def test_zero_failures_rate():
    assert failure_rate_per_hour(5000.0, 0) == 0.0
    with pytest.raises(ValueError):
        mtbf_hours(5000.0, 0)


def test_exponential_reliability():
    assert math.isclose(exponential_reliability(100.0, 0.001), math.exp(-0.1))
    assert exponential_reliability(0.0, 0.001) == 1.0


def test_inherent_availability():
    assert math.isclose(inherent_availability(990.0, 10.0), 0.99)


def test_weibull_reliability():
    assert math.isclose(weibull_reliability(500.0, 1000.0, 2.0), math.exp(-0.25))


def test_invalid_inputs():
    with pytest.raises(ValueError):
        mtbf_hours(0.0, 1)
    with pytest.raises(ValueError):
        exponential_reliability(-1.0, 0.01)
    with pytest.raises(ValueError):
        weibull_reliability(10.0, 0.0, 1.5)
