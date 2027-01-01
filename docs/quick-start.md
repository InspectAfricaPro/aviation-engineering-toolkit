# Quick Start

Import public functions from `aviation_engineering_toolkit.analysis`:

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
)

operating_hours = 18_500.0
failures = 7
mttr_hours = 28.0

mtbf = mtbf_hours(operating_hours, failures)
failure_rate = failure_rate_per_hour(operating_hours, failures)
availability = inherent_availability(mtbf, mttr_hours)
reliability = exponential_reliability(100.0, failure_rate)

print(mtbf)
print(failure_rate)
print(availability)
print(reliability)
```

All time values in this calculation use hours. The exponential model assumes
a constant failure rate and does not represent an approved aircraft-system
reliability model.

See [Reliability engineering](reliability.md) for formulas and limitations.
