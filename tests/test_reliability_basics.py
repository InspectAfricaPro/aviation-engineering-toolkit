import math
import os
import subprocess
import sys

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


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_reliability_functions_reject_non_finite_values(value):
    with pytest.raises(ValueError):
        mtbf_hours(value, 1)
    with pytest.raises(ValueError):
        failure_rate_per_hour(value, 1)
    with pytest.raises(ValueError):
        exponential_reliability(10.0, value)
    with pytest.raises(ValueError):
        inherent_availability(100.0, value)
    with pytest.raises(ValueError):
        weibull_reliability(10.0, value, 1.5)


def test_invalid_types_are_rejected():
    with pytest.raises(TypeError):
        mtbf_hours(True, 1)
    with pytest.raises(TypeError):
        failure_rate_per_hour(100.0, 1.5)
    with pytest.raises(TypeError):
        exponential_reliability("10", 0.01)


def test_extremely_large_failure_counts_are_rejected_cleanly():
    with pytest.raises(ValueError, match="failures must be finite"):
        mtbf_hours(100.0, 10**400)
    with pytest.raises(ValueError, match="failures must be finite"):
        failure_rate_per_hour(100.0, 10**400)


def test_exponential_reliability_is_a_probability():
    reliability = exponential_reliability(100.0, 0.001)
    assert 0.0 <= reliability <= 1.0
    assert reliability < 1.0


def test_exponential_reliability_handles_overflow_as_zero():
    assert exponential_reliability(float.fromhex("0x1.0p1023"), 1.0) == 0.0


def test_weibull_reliability_handles_boundary_and_extreme_values():
    assert weibull_reliability(0.0, 100.0, 2.0) == 1.0
    assert weibull_reliability(100.0, 100.0, 1.0) == pytest.approx(
        math.exp(-1.0)
    )
    assert weibull_reliability(float.fromhex("0x1.0p1023"), 1.0, 1.0) == 0.0


def test_inherent_availability_is_stable_for_large_values():
    availability = inherent_availability(float.fromhex("0x1.0p1023"), 1.0)
    assert availability == pytest.approx(1.0)


def test_standalone_reliability_import():
    module_directory = os.path.join(
        os.getcwd(), "tools", "analysis", "reliability_basics"
    )
    environment = os.environ.copy()
    environment["PYTHONPATH"] = module_directory
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "from reliability import mean_time_between_failures, "
                "failure_rate, basic_availability; "
                "assert mean_time_between_failures(100, 2) == 50; "
                "assert failure_rate(100, 2) == 0.02; "
                "assert abs(basic_availability(90, 10) - 0.9) < 1e-12"
            ),
        ],
        check=False,
        capture_output=True,
        env=environment,
        text=True,
    )

    assert result.returncode == 0, result.stderr
