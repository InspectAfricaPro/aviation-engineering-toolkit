"""Reference metadata for reproducible engineering calculations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ReferenceMetadata:
    """Describe an implemented reference calculation."""

    name: str
    formula: str
    units: str
    assumptions: tuple[str, ...]
    source: str


RELIABILITY_REFERENCE = ReferenceMetadata(
    name="Exponential reliability",
    formula="R(t) = exp(-lambda * t)",
    units="time and failure-rate reciprocal time must use the same unit",
    assumptions=("constant failure rate", "one consistent time unit"),
    source="Standard reliability engineering exponential-model definition",
)

WEIBULL_REFERENCE = ReferenceMetadata(
    name="Two-parameter Weibull reliability",
    formula="R(t) = exp(-(t / eta)^beta)",
    units="time and scale use the same unit; shape is dimensionless",
    assumptions=("positive scale", "positive shape", "two-parameter model"),
    source="Standard two-parameter Weibull reliability definition",
)

ISA_REFERENCE = ReferenceMetadata(
    name="Tropospheric ISA",
    formula="T = T0 - L h; p = p0 * (T / T0)^EXPONENT",
    units="altitude in metres; temperature in kelvin; pressure in pascals",
    assumptions=("troposphere", "constant lapse rate", "dry-air reference model"),
    source="International Standard Atmosphere tropospheric reference model",
)
