# Engineering Validation Register

## Validation approach

- Reference fixtures are stored as JSON and exercised by automated tests.
- Public calculation families include normal, boundary, invalid, and numerical
  behavior tests.
- Coverage is measured and enforced on the public and compatibility packages.
- Passing tests establish software behavior only; they do not validate
  operational suitability.

## Model limitations

| Area | Explicit limitations |
|---|---|
| Reliability | Simplified models, no censored observations or repair dependencies |
| Maintenance | Reference metrics only, no approved intervals or task requirements |
| Atmosphere | Tropospheric ISA reference model through 11,000 m |
| Airspeed | Ideal-gas or incompressible relationships; no instrument correction |
| Flight mechanics | Steady-state point-mass simplifications |
| Propulsion | Idealized steady-flow relationships |

## Reproducibility

Reference fixtures and formulas are version-controlled. Changes to fixture
values require independent calculation review and documentation of the change.

## Future work

See [Future validation work](future-validation.md) for planned validation
expansion. Proposed changes must distinguish software testing from engineering
model validation.
