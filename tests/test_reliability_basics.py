import math
import os
import subprocess
import sys

import pytest

from aviation_engineering_toolkit import __version__
from aviation_engineering_toolkit.analysis import mtbf_hours as public_mtbf_hours
from aviation_engineering_toolkit.analysis.reliability_basics import (
    weibull_cdf as public_weibull_cdf,
)
from tools.analysis.reliability_basics.block_diagrams import (
    parallel_system_reliability,
    series_system_reliability,
)
from tools.analysis.reliability_basics.metrics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_cdf,
    weibull_hazard,
    weibull_pdf,
    weibull_reliability,
)


def test_primary_package_exports_are_importable():
    assert __version__ == "0.1.0"
    assert public_mtbf_hours(100.0, 2) == 50.0
    assert public_weibull_cdf(0.0, 10.0, 2.0) == 0.0


def test_primary_and_compatibility_exports_match():
    from aviation_engineering_toolkit.analysis.aerospace import (
        convert_length as public_convert_length,
    )
    from tools.analysis.aerospace import convert_length as legacy_convert_length

    assert public_convert_length is legacy_convert_length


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


def test_series_system_reliability():
    assert series_system_reliability([0.9, 0.8, 0.95]) == pytest.approx(0.684)


def test_parallel_system_reliability():
    assert parallel_system_reliability([0.9, 0.8, 0.95]) == pytest.approx(
        1.0 - 0.1 * 0.2 * 0.05
    )


def test_single_component_block_diagrams():
    assert series_system_reliability([0.73]) == 0.73
    assert parallel_system_reliability([0.73]) == 0.73


def test_block_diagrams_reject_invalid_probabilities():
    with pytest.raises(ValueError, match="must not be empty"):
        series_system_reliability([])
    with pytest.raises(ValueError, match="between 0 and 1"):
        parallel_system_reliability([0.5, 1.01])
    with pytest.raises(ValueError, match="must be finite"):
        series_system_reliability([float("nan")])
    with pytest.raises(TypeError):
        parallel_system_reliability([True])


def test_weibull_cdf_is_complementary_to_reliability():
    time_hours = 500.0
    scale_eta = 1000.0
    shape_beta = 2.0

    reliability = weibull_reliability(time_hours, scale_eta, shape_beta)
    cdf = weibull_cdf(time_hours, scale_eta, shape_beta)

    assert math.isclose(reliability + cdf, 1.0)


def test_weibull_pdf_and_hazard_satisfy_reliability_identity():
    time_hours = 500.0
    scale_eta = 1000.0
    shape_beta = 2.0

    pdf = weibull_pdf(time_hours, scale_eta, shape_beta)
    hazard = weibull_hazard(time_hours, scale_eta, shape_beta)
    reliability = weibull_reliability(time_hours, scale_eta, shape_beta)

    assert math.isclose(pdf, hazard * reliability)


def test_weibull_distribution_boundaries():
    assert weibull_cdf(0.0, 100.0, 2.0) == 0.0
    assert weibull_pdf(0.0, 100.0, 1.0) == 0.01
    assert weibull_hazard(0.0, 100.0, 1.0) == 0.01
    assert weibull_pdf(0.0, 100.0, 2.0) == 0.0
    assert weibull_hazard(0.0, 100.0, 2.0) == 0.0
    assert weibull_pdf(float.fromhex("0x1.0p1023"), 1.0, 2.0) == 0.0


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
    with pytest.raises(ValueError):
        weibull_cdf(10.0, value, 1.5)
    with pytest.raises(ValueError):
        weibull_pdf(10.0, value, 1.5)
    with pytest.raises(ValueError):
        weibull_hazard(10.0, value, 1.5)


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
