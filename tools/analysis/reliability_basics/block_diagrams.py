"""Reliability block-diagram calculations for independent components."""

from __future__ import annotations

import math
from collections.abc import Iterable
from numbers import Real


def _validate_probabilities(
    component_reliabilities: Iterable[Real],
) -> tuple[float, ...]:
    probabilities = tuple(component_reliabilities)
    if not probabilities:
        raise ValueError("component_reliabilities must not be empty")

    validated = []
    for index, probability in enumerate(probabilities):
        if isinstance(probability, bool) or not isinstance(probability, Real):
            raise TypeError(
                f"component_reliabilities[{index}] must be a real number"
            )
        try:
            numeric_probability = float(probability)
        except OverflowError as error:
            raise ValueError(
                f"component_reliabilities[{index}] must be finite"
            ) from error
        if not math.isfinite(numeric_probability):
            raise ValueError(
                f"component_reliabilities[{index}] must be finite"
            )
        if not 0.0 <= numeric_probability <= 1.0:
            raise ValueError(
                f"component_reliabilities[{index}] must be between 0 and 1"
            )
        validated.append(numeric_probability)

    return tuple(validated)


def series_system_reliability(component_reliabilities: Iterable[Real]) -> float:
    """Compute reliability for independent components in series.

    The calculation is ``R_system = product(R_i)``. Each component reliability
    must be in the inclusive range from zero to one.

    Raises:
        TypeError: If a component reliability is not a real number.
        ValueError: If the iterable is empty or a reliability is non-finite or
            outside the range from zero to one.
    """
    probabilities = _validate_probabilities(component_reliabilities)
    return math.prod(probabilities)


def parallel_system_reliability(component_reliabilities: Iterable[Real]) -> float:
    """Compute reliability for independent components in parallel.

    The calculation is ``R_system = 1 - product(1 - R_i)``. Each component
    reliability must be in the inclusive range from zero to one.

    Raises:
        TypeError: If a component reliability is not a real number.
        ValueError: If the iterable is empty or a reliability is non-finite or
            outside the range from zero to one.
    """
    probabilities = _validate_probabilities(component_reliabilities)
    failure_probability = math.prod(
        1.0 - probability for probability in probabilities
    )
    return 1.0 - failure_probability
