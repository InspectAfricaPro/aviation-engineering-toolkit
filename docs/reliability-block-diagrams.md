# Reliability Block Diagrams

The block-diagram helpers calculate system reliability for independent
components.

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    parallel_system_reliability,
    series_system_reliability,
)
```

## Series system

For independent components:

\[
R_{\mathrm{system}}=\prod_i R_i
\]

```python
series_system_reliability([0.99, 0.97, 0.995])
```

## Parallel system

\[
R_{\mathrm{system}}=1-\prod_i(1-R_i)
\]

```python
parallel_system_reliability([0.99, 0.97])
```

Component reliabilities must be finite real values between zero and one,
inclusive. The iterable must not be empty.

!!! warning

    Independence is an explicit assumption. Repair dependencies and shared
    environmental, mission, or maintenance effects are not modeled.
