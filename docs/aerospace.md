# Aerospace Fundamentals

The aerospace namespace provides SI-based reference calculations for
education and research.

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    isa_density_kg_per_m3,
    mach_number,
    speed_of_sound_m_per_s,
)
```

## Standard atmosphere

The tropospheric ISA implementation uses:

\[
T=T_0-Lh
\]

with \(T_0=288.15\,\mathrm{K}\), \(L=0.0065\,\mathrm{K/m}\), and altitudes from
0 to 11,000 m. Pressure follows a constant-lapse-rate relationship and density
uses \( \rho=p/(RT) \).

## Speed of sound and Mach number

\[
a=\sqrt{\gamma RT}, \qquad M=\frac{V}{a}
\]

The implementation uses \(\gamma=1.4\), \(R=287.05287\,\mathrm{J/(kg\,K)}\),
and static temperature in kelvin.

## Airspeed references

CAS/TAS conversions use an incompressible density-ratio relationship:

\[
TAS=CAS\sqrt{\frac{\rho_0}{\rho}}, \qquad
CAS=TAS\sqrt{\frac{\rho}{\rho_0}}
\]

These relationships do not include compressibility corrections or instrument
error models.
