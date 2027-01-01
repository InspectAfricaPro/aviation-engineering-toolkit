# Aviation Engineering Toolkit

The Aviation Engineering Toolkit provides small, inspectable reference
calculations for aviation research, maintenance analysis, and engineering
education.

It is intended for software developers, engineering researchers, students,
and maintenance professionals who need reproducible implementations for
controlled reference use. The project is maintained independently by
[Inspect Africa Pro](https://inspectafricapro.com/) and is not an official
publication or approved source of maintenance data.

!!! warning "Reference use only"

    The toolkit does not establish aircraft airworthiness, regulatory
    compliance, approved maintenance intervals, or operational authorization.
    Passing software tests does not validate an engineering model for a
    particular aircraft or system.

## Current scope

The current implementation includes:

- reliability metrics, two-parameter Weibull functions, and independent
  series/parallel reliability block diagrams;
- maintenance interval tracking and performance indicators;
- aerospace unit conversions;
- tropospheric standard-atmosphere and airspeed references;
- steady-state flight-mechanics references;
- idealized lift, drag, wing-loading, propulsion, and power calculations;
- numerical validation helpers and reference metadata.

See [Project scope](project.md) for the supported areas and [Engineering
responsibility](responsibility.md) for use boundaries.

## Supported Python

The package supports Python 3.11 through 3.14. All time-related inputs in a
calculation must use the same unit unless the function explicitly defines
otherwise.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

See [Installation](installation.md) for Windows instructions and development
dependencies.

## Short example

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    mtbf_hours,
)

mtbf = mtbf_hours(18_500.0, 7)
failure_rate = failure_rate_per_hour(18_500.0, 7)
reliability = exponential_reliability(100.0, failure_rate)

print(f"MTBF: {mtbf:.1f} hours")
print(f"100-hour reliability: {reliability:.6f}")
```

The example uses a constant failure-rate assumption and consistent time units.
It does not represent an approved aircraft-system reliability model.

## Continue

- Review the [public API](api.md) and [API policy](api-policy.md).
- Read [mathematical assumptions](assumptions.md), [known limitations](limitations.md),
  and the [validation register](validation.md).
- Set up [development](development-environment.md) or run the
  [checked-in examples](examples.md).
- Read the [contributor guide](contributor-guide.md) before proposing changes.
