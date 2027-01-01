import json
from pathlib import Path

import pytest

from aviation_engineering_toolkit import (
    ISA_REFERENCE,
    RELIABILITY_REFERENCE,
    WEIBULL_REFERENCE,
)
from aviation_engineering_toolkit.analysis.aerospace import (
    isa_density_kg_per_m3,
    isa_pressure_pa,
    isa_temperature_k,
)
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    weibull_reliability,
)

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "reference_calculations.json"


def test_reference_metadata_is_immutable():
    assert RELIABILITY_REFERENCE.name == "Exponential reliability"
    assert RELIABILITY_REFERENCE.formula == "R(t) = exp(-lambda * t)"
    assert WEIBULL_REFERENCE.units == (
        "time and scale use the same unit; shape is dimensionless"
    )
    assert ISA_REFERENCE.assumptions == (
        "troposphere",
        "constant lapse rate",
        "dry-air reference model",
    )


def test_reference_calculation_fixtures():
    fixture = json.loads(FIXTURE_PATH.read_text())

    exponential = fixture["exponential_reliability"]
    assert exponential_reliability(
        exponential["time_hours"],
        exponential["failure_rate_per_hour"],
    ) == pytest.approx(exponential["expected"])

    weibull = fixture["weibull_reliability"]
    assert weibull_reliability(
        weibull["time_hours"],
        weibull["scale_eta"],
        weibull["shape_beta"],
    ) == pytest.approx(weibull["expected"])

    isa = fixture["isa_sea_level"]
    assert isa_temperature_k(isa["altitude_m"]) == pytest.approx(
        isa["temperature_k"]
    )
    assert isa_pressure_pa(isa["altitude_m"]) == pytest.approx(isa["pressure_pa"])
    assert isa_density_kg_per_m3(isa["altitude_m"]) == pytest.approx(
        isa["density_kg_per_m3"], rel=1e-3
    )
