"""Compatibility import for shared numerical helpers."""

from tools.analysis.numerics import (
    approximately_equal,
    linear_interpolate,
    require_finite_real,
    require_non_negative,
    require_positive,
    safe_ratio,
)

__all__ = [
    "approximately_equal",
    "linear_interpolate",
    "require_finite_real",
    "require_non_negative",
    "require_positive",
    "safe_ratio",
]
