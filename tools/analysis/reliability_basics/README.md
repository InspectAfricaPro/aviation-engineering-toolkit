# Reliability Basics

Reference implementations of common reliability calculations for educational
and research use.

## Primary API

- `mtbf_hours(operating_hours, failures)`
- `failure_rate_per_hour(operating_hours, failures)`
- `exponential_reliability(time_hours, failure_rate)`
- `inherent_availability(mtbf_hours, mttr_hours)`
- `weibull_reliability(time_hours, scale_eta, shape_beta)`
- `weibull_cdf(time_hours, scale_eta, shape_beta)`
- `weibull_pdf(time_hours, scale_eta, shape_beta)`
- `weibull_hazard(time_hours, scale_eta, shape_beta)`
- `series_system_reliability(component_reliabilities)`
- `parallel_system_reliability(component_reliabilities)`

The compatibility API in `reliability.py` retains:

- `mean_time_between_failures(operating_hours, number_of_failures)`
- `failure_rate(operating_hours, number_of_failures)`
- `basic_availability(mtbf, mttr)`
- `summary_stats(values)`

All time parameters must use the same unit. The formulas assume the model
conditions documented in the package docstrings and in the repository
[README](../../../README.md).

The Weibull CDF, PDF, and hazard functions use the standard two-parameter
Weibull model. The CDF is `1 - R(t)`, the PDF is `f(t) = h(t) * R(t)`, and
the hazard is `(beta / eta) * (t / eta)^(beta - 1)`. These functions remain
reference calculations and do not establish an aircraft-system model.

Series and parallel block-diagram calculations assume independent components
and equal-time reliability values. Series reliability is the product of
component reliabilities. Parallel reliability is one minus the product of
component failure probabilities.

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
