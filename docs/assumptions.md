# Engineering Assumptions

## Reliability

- MTBF uses observed operating time divided by observed failures.
- Exponential reliability assumes a constant failure rate.
- Weibull reliability uses a two-parameter model with positive scale and shape.
- Block-diagram calculations assume independent components.

## Maintenance

- Utilization and interval calculations use consistent, explicitly supplied
  time or usage units.
- Performance indicators are descriptive reference metrics.
- No maintenance interval or operational task requirement is established.

## Aerospace

- Unit conversions use the documented standard factors.
- Tropospheric atmosphere calculations use ISA lapse-rate assumptions below
  11,000 m.
- Airspeed relationships use ideal-gas or incompressible reference assumptions
  where documented.
- Flight-mechanics calculations use steady-state, point-mass simplifications.
- Propulsion calculations use idealized steady-flow assumptions.

Passing software tests does not validate a model for an aircraft or system.
The reproducible fixture values used for independent checks are stored in
`tests/fixtures/reference_calculations.json`.
