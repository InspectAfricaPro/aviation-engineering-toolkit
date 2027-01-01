import math

from hypothesis import given
from hypothesis import strategies as st

from aviation_engineering_toolkit.analysis.aerospace import (
    calibrated_airspeed_from_tas,
    convert_length,
    isa_density_kg_per_m3,
    isa_pressure_pa,
    isa_temperature_k,
    mach_number,
    speed_of_sound_m_per_s,
    true_airspeed_from_cas,
)
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    weibull_cdf,
    weibull_hazard,
    weibull_pdf,
    weibull_reliability,
)


@given(
    time_hours=st.floats(min_value=0.0, max_value=1e6, allow_nan=False),
    failure_rate=st.floats(min_value=0.0, max_value=1e-3, allow_nan=False),
)
def test_exponential_reliability_is_probability(time_hours, failure_rate):
    reliability = exponential_reliability(time_hours, failure_rate)

    assert 0.0 <= reliability <= 1.0


@given(
    time_hours=st.floats(min_value=0.0, max_value=1e6, allow_nan=False),
    scale_eta=st.floats(min_value=1e-6, max_value=1e6, allow_nan=False),
    shape_beta=st.floats(min_value=0.1, max_value=10.0, allow_nan=False),
)
def test_weibull_pdf_hazard_reliability_identity(
    time_hours, scale_eta, shape_beta
):
    reliability = weibull_reliability(time_hours, scale_eta, shape_beta)
    cdf = weibull_cdf(time_hours, scale_eta, shape_beta)
    pdf = weibull_pdf(time_hours, scale_eta, shape_beta)
    hazard = weibull_hazard(time_hours, scale_eta, shape_beta)

    assert math.isclose(reliability + cdf, 1.0, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(
        pdf,
        hazard * reliability,
        rel_tol=1e-10,
        abs_tol=1e-12,
    )


@given(
    cas=st.floats(min_value=0.0, max_value=1e3, allow_nan=False),
    density=st.floats(min_value=0.1, max_value=2.0, allow_nan=False),
)
def test_cas_tas_round_trip(cas, density):
    tas = true_airspeed_from_cas(cas, density)

    assert math.isclose(
        calibrated_airspeed_from_tas(tas, density),
        cas,
        rel_tol=1e-12,
        abs_tol=1e-12,
    )


@given(
    altitude=st.floats(
        min_value=0.0,
        max_value=11000.0,
        allow_nan=False,
    )
)
def test_isa_density_is_positive_and_finite(altitude):
    assert math.isfinite(isa_temperature_k(altitude))
    assert math.isfinite(isa_pressure_pa(altitude))
    assert isa_density_kg_per_m3(altitude) > 0.0


@given(
    speed=st.floats(min_value=0.0, max_value=1000.0, allow_nan=False),
    temperature=st.floats(min_value=216.65, max_value=288.15, allow_nan=False),
)
def test_mach_number_is_non_negative(speed, temperature):
    assert mach_number(speed, temperature) >= 0.0
    assert math.isfinite(speed_of_sound_m_per_s(temperature))


@given(
    value=st.floats(
        min_value=-1e9,
        max_value=1e9,
        allow_nan=False,
    )
)
def test_length_conversion_round_trip(value):
    metres = convert_length(value, "m", "ft")

    assert math.isclose(
        convert_length(metres, "ft", "m"),
        value,
        rel_tol=1e-12,
        abs_tol=1e-12,
    )
