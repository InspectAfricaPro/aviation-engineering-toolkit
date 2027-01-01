# Propulsion Reference Calculations

The propulsion namespace provides idealized steady-flow references using SI
units.

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    ideal_jet_thrust_n,
    propulsive_efficiency,
    thrust_power_w,
)
```

## Thrust power

\[
P=FV
\]

## Ideal propulsive efficiency

\[
\eta_p=\frac{2V_0}{V_0+V_j}
\]

This simple jet-flow model requires non-negative velocities and rejects a
case where both aircraft and jet velocity are zero.

## Ideal momentum thrust

\[
F=\dot m(V_j-V_0)
\]

The implementation accepts non-negative mass flow and velocity magnitudes.

!!! warning

    These equations are idealized and do not establish engine or aircraft
    performance, certification, or operational suitability.
