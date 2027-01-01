# Project Scope

## Purpose

Aviation Engineering Toolkit implements bounded, inspectable reference
calculations for research, education, and software development. The project
focuses on reproducibility and explicit assumptions rather than operational
approval.

## Implemented areas

| Area | Implemented functionality |
|---|---|
| Reliability | MTBF, failure rate, exponential reliability, inherent availability, two-parameter Weibull metrics, series and parallel block diagrams |
| Maintenance | Interval utilization and remaining usage, projected utilization, MTTR, completion rate, and utilization ratio |
| Aerospace | Unit conversions, ISA troposphere, ideal-gas speed of sound, Mach number, and incompressible CAS/TAS references |
| Performance | Wing loading, power-to-weight, lift, and drag references |
| Flight mechanics | Steady level-flight lift, coordinated-turn load factor, turn radius, and turn rate |
| Propulsion | Thrust power, ideal propulsive efficiency, and ideal momentum thrust |
| Numerical support | Finite-real validation, safe ratios, approximate comparison, and linear interpolation |

## Not in scope

The toolkit does not provide:

- approved maintenance data or procedures;
- aircraft-specific performance data;
- certification or airworthiness evidence;
- regulatory interpretations or compliance determinations;
- operational flight or maintenance authorization;
- real-time aircraft-system integration;
- validated models for a particular aircraft or environment.

## Public interfaces

The primary namespace is `aviation_engineering_toolkit`. The
`tools.analysis` namespace remains available as a compatibility interface,
particularly for reliability calculations.
