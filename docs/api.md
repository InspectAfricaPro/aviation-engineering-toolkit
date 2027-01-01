# Public API Reference

The primary import namespace is
`aviation_engineering_toolkit.analysis`. The older `tools.analysis` namespace
remains available for compatibility.

## Reliability

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_reliability,
)
```

Available functions include:

- MTBF and failure-rate calculations;
- exponential and two-parameter Weibull reliability;
- Weibull CDF, PDF, and hazard functions;
- inherent availability; and
- series and parallel independent-component reliability block diagrams.

All time values passed to a calculation must use the same unit. Reliability
models are reference implementations and do not establish aircraft
airworthiness or approved maintenance data.

## Maintenance

```python
from aviation_engineering_toolkit.analysis.maintenance import (
    interval_remaining,
    interval_utilization,
    maintenance_completion_rate,
    mean_time_to_repair,
)
```

The maintenance namespace provides reference utilization, interval, MTTR,
completion-rate, and utilization-ratio calculations. It does not define
approved maintenance intervals or operational task requirements.

## Aerospace

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    convert_length,
    isa_density_kg_per_m3,
    mach_number,
    wing_loading,
)
```

The aerospace namespace provides unit conversions, tropospheric standard
atmosphere calculations, Mach and incompressible CAS/TAS relationships,
performance equations, flight-mechanics references, and idealized propulsion
calculations.

These functions are reference calculations and do not constitute flight,
maintenance, certification, or operational guidance.

Reference metadata is available from
`aviation_engineering_toolkit.reference_data`, including formula text, units,
assumptions, and source descriptions.

See [validation register](validation.md) for reproducibility and limitations.

## Numerical utilities

```python
from aviation_engineering_toolkit.analysis.numerics import (
    approximately_equal,
    linear_interpolate,
    require_finite_real,
    safe_ratio,
)
```

Numerical helpers reject booleans, non-finite values, and invalid ranges
unless a function documents otherwise.
