import math

import pytest

from tools.analysis.numerics import (
    approximately_equal,
    linear_interpolate,
    require_finite_real,
    require_non_negative,
    require_positive,
    safe_ratio,
)


def test_require_finite_real():
    assert require_finite_real("value", 3) == 3.0
    assert require_non_negative("value", 0) == 0.0
    assert require_positive("value", 1) == 1.0


def test_safe_ratio():
    assert safe_ratio(3.0, 2.0) == 1.5


def test_approximately_equal():
    assert approximately_equal(1.0, 1.0 + 1e-10)


def test_linear_interpolate():
    assert linear_interpolate(10.0, 20.0, 0.25) == 12.5


@pytest.mark.parametrize(
    ("function", "arguments"),
    [
        (require_finite_real, ("value", float("nan"))),
        (safe_ratio, (1.0, 0.0)),
        (approximately_equal, (1.0, float("inf"))),
        (linear_interpolate, (10.0, 20.0, 1.1)),
    ],
)
def test_numerical_helpers_reject_invalid_values(function, arguments):
    with pytest.raises(ValueError):
        function(*arguments)


def test_range_helpers_reject_invalid_values():
    with pytest.raises(ValueError, match="non-negative"):
        require_non_negative("value", -1)
    with pytest.raises(ValueError, match="greater than 0"):
        require_positive("value", 0)


def test_numerical_helpers_reject_invalid_types():
    with pytest.raises(TypeError):
        require_finite_real("value", True)
    with pytest.raises(TypeError):
        safe_ratio("1", 2)


def test_numerical_helpers_handle_extreme_finite_values():
    large = float.fromhex("0x1.0p1023")
    assert math.isfinite(linear_interpolate(-large, large, 0.5))
