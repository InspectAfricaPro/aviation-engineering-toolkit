# Reliability Basics

Reference implementations of common reliability calculations for educational
and research use.

## Primary API

- `mtbf_hours(operating_hours, failures)`
- `failure_rate_per_hour(operating_hours, failures)`
- `exponential_reliability(time_hours, failure_rate)`
- `inherent_availability(mtbf_hours, mttr_hours)`
- `weibull_reliability(time_hours, scale_eta, shape_beta)`

The compatibility API in `reliability.py` retains:

- `mean_time_between_failures(operating_hours, number_of_failures)`
- `failure_rate(operating_hours, number_of_failures)`
- `basic_availability(mtbf, mttr)`
- `summary_stats(values)`

All time parameters must use the same unit. The formulas assume the model
conditions documented in the package docstrings and in the repository
[README](../../../README.md).

```python
from tools.analysis.reliability_basics import (
    inherent_availability,
    mtbf_hours,
)

mtbf = mtbf_hours(12000, 6)
availability = inherent_availability(mtbf, 40)
print(f"MTBF: {mtbf:.1f} hours")
print(f"Inherent availability: {availability:.4f}")
```

## Limitations

These simplified models do not represent every failure, repair, and operational
dependency in an aircraft system. They do not constitute approved maintenance
data, airworthiness determinations, or regulatory guidance.
