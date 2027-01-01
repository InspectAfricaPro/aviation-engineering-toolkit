# Reliability Engineering

The reliability namespace provides reference metrics and simplified probability
models.

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
)
```

## MTBF and failure rate

Given operating time \(T\) and observed failures \(N\):

\[
\mathrm{MTBF} = \frac{T}{N}, \qquad \lambda = \frac{N}{T}
\]

`mtbf_hours` raises `ValueError` when failures are zero. `failure_rate_per_hour`
allows zero failures and returns zero. Both require a positive finite operating
time and integer failure count.

## Exponential reliability

\[
R(t)=e^{-\lambda t}
\]

This model assumes a constant failure rate. Time and the reciprocal of failure
rate must use the same unit.

## Inherent availability

\[
A_i = \frac{\mathrm{MTBF}}{\mathrm{MTBF}+\mathrm{MTTR}}
\]

MTBF and MTTR must use the same unit. MTBF must be positive and MTTR
non-negative.

## Two-parameter Weibull

\[
R(t)=e^{-(t/\eta)^\beta}
\]

The scale \(\eta\) and time \(t\) use the same unit. Shape \(\beta\) is
dimensionless and both scale and shape must be positive.

The namespace also provides `weibull_cdf`, `weibull_pdf`, and `weibull_hazard`.
The Weibull PDF and hazard can return infinity at \(t=0\) for shape less than
one, as defined by the implementation's numerical behavior.

!!! warning

    These functions do not account for censored observations, repair
    dependencies, maintenance-induced failures, mission profiles,
    environmental effects, or system interactions.
