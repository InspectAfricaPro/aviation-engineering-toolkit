# Known Limitations

## Reliability

- Exponential reliability assumes a constant failure rate.
- Weibull reliability assumes a two-parameter model.
- Time inputs must use the same unit.
- Censored observations are not represented.
- Repair dependencies are not modeled.
- Maintenance-induced failures are not represented.
- Mission profiles, environmental effects, and system interactions are outside
  the supplied models.

## Maintenance

- Metrics are descriptive and unit-neutral.
- They do not establish approved intervals or operational requirements.
- Supplied counts and usage values are assumed to be internally consistent.

## Aerospace

- ISA calculations cover only the tropospheric reference section through
  11,000 m.
- Airspeed relationships omit compressibility and instrument corrections.
- Flight-mechanics calculations use steady-state point-mass simplifications.
- Propulsion calculations use idealized steady-flow assumptions.
- Performance equations require explicit coefficients and do not establish
  aircraft capability.

## Project-wide

The toolkit does not establish airworthiness, regulatory compliance, approved
maintenance data, or operational suitability.
