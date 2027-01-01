# Maintenance Engineering

The maintenance namespace provides unit-neutral reference calculations. It
does not establish approved intervals or operational maintenance decisions.

```python
from aviation_engineering_toolkit.analysis.maintenance import (
    interval_remaining,
    interval_utilization,
    mean_time_to_repair,
    maintenance_completion_rate,
    projected_utilization,
    utilization_ratio,
)
```

## Interval calculations

\[
U=\frac{u}{L}, \qquad R=L-u, \qquad
U_{\mathrm{projected}}=\frac{u+a}{L}
\]

`u` is usage since interval start, `L` is the configured interval limit, and
`a` is planned additional usage. Use the same time or usage unit for all
arguments.

`interval_utilization` and `projected_utilization` may exceed one according to
the supplied values. `interval_remaining` becomes negative when usage exceeds
the configured limit.

## Performance indicators

\[
\mathrm{MTTR}=\frac{T_{\mathrm{repair}}}{N_{\mathrm{actions}}}, \qquad
\mathrm{Completion}=\frac{N_{\mathrm{completed}}}{N_{\mathrm{planned}}}
\]

`maintenance_completion_rate` requires completed actions not to exceed planned
actions. `utilization_ratio` compares actual and planned utilization using
matching units.

!!! warning

    These are descriptive reference metrics. They do not define operational
    targets, approved maintenance tasks, or aircraft-specific requirements.
