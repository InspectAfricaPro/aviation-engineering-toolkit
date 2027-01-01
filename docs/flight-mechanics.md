# Flight Mechanics

The flight-mechanics namespace implements simplified steady-state point-mass
references using SI units.

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    level_flight_lift_required,
    load_factor_from_bank_angle,
    turn_radius_m,
    turn_rate_rad_per_s,
)
```

## Level flight

For steady, level, unaccelerated flight:

\[
L=W
\]

## Coordinated level turn

\[
n=\frac{1}{\cos\phi}, \qquad
R=\frac{V^2}{g|\tan\phi|}, \qquad
\omega=\frac{g|\tan\phi|}{V}
\]

Here \(\phi\) is bank angle in degrees, \(V\) is true airspeed in m/s, and
\(g=9.80665\,\mathrm{m/s^2}\).

The load-factor function accepts bank angles strictly between -90 and 90
degrees. Turn-radius and turn-rate functions require a non-zero bank magnitude
strictly below 90 degrees and positive speed for turn rate.

!!! warning

    These point-mass formulas omit aircraft-specific effects and are not
    operational maneuver planning guidance.
