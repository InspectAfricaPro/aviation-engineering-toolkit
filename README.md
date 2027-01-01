# Aviation Engineering Toolkit

Reference engineering calculations and software tools for aviation research,
maintenance analysis, and education.

This repository is maintained independently by Inspect Africa Pro. It is an
open-source project, not an official publication or approved source of
maintenance data.

## Purpose

The toolkit provides small, inspectable implementations of engineering
calculations intended for:

- software developers building aviation or aerospace analysis tools;
- engineering researchers reproducing and testing calculations;
- students learning reliability concepts; and
- maintenance professionals evaluating methods in a controlled reference
  environment.

The current implementation covers a limited set of reliability basics:

- Mean Time Between Failures (MTBF);
- failure rate;
- exponential reliability under a constant-failure-rate assumption;
- inherent availability using MTBF and MTTR; and
- two-parameter Weibull reliability, CDF, probability density, and hazard
  functions.
- independent-component series and parallel reliability block diagrams.
- maintenance utilization and interval tracking reference calculations.
- maintenance performance indicators for MTTR, completion rate, and utilization
  ratio.
- common aerospace unit conversions for length, speed, pressure, time, and
  temperature.
- tropospheric standard-atmosphere temperature, pressure, density, and
  dynamic pressure reference calculations.
- ideal-gas speed of sound, Mach number, and incompressible CAS/TAS reference
  calculations.
- reference wing loading, power-to-weight, lift, and drag calculations.
- steady-state point-mass flight-mechanics reference calculations.
- idealized propulsion thrust, power, and efficiency reference calculations.

These models are reference implementations with explicitly limited
assumptions. They do not independently establish aircraft airworthiness,
regulatory compliance, or suitability for an operational decision.

## Engineering assumptions

The reliability calculations use the following definitions:

| Function | Definition |
|---|---|
| `mtbf_hours(operating_hours, failures)` | `operating_hours / failures` |
| `failure_rate_per_hour(operating_hours, failures)` | `failures / operating_hours` |
| `exponential_reliability(time_hours, failure_rate)` | `exp(-failure_rate * time_hours)` |
| `inherent_availability(mtbf_hours, mttr_hours)` | `MTBF / (MTBF + MTTR)` |
| `weibull_reliability(time_hours, scale_eta, shape_beta)` | `exp(-(time / eta)^beta)` |

All time values passed to a calculation must use the same unit. The examples
use operating hours. The formulas do not account for censored observations,
repair dependencies, maintenance-induced failures, mission profiles,
environmental effects, or system interactions.

The exponential model assumes a constant failure rate. The Weibull model
assumes a two-parameter Weibull distribution with a positive scale and shape.
No calculation in this repository should be represented as a universal
model of aircraft-system reliability.

## Installation

The package supports Python 3.11 through 3.14. CI tests each supported minor
version on pull requests targeting `main` and on manual runs.

```bash
git clone https://github.com/InspectAfricaPro/aviation-engineering-toolkit.git
cd aviation-engineering-toolkit
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

On Windows, activate the environment with:

```text
.venv\Scripts\activate
```

Install development tools separately when running tests or lint checks:

```bash
python -m pip install -e ".[dev]"
```

The repository does not require third-party runtime dependencies.

## Quick start

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_cdf,
    weibull_hazard,
    weibull_pdf,
)

operating_hours = 18500.0
failures = 7
mttr_hours = 28.0

mtbf = mtbf_hours(operating_hours, failures)
failure_rate = failure_rate_per_hour(operating_hours, failures)
availability = inherent_availability(mtbf, mttr_hours)
reliability = exponential_reliability(100.0, failure_rate)
weibull_probability = weibull_cdf(100.0, 1000.0, 2.0)
weibull_density = weibull_pdf(100.0, 1000.0, 2.0)
weibull_hazard_rate = weibull_hazard(100.0, 1000.0, 2.0)

print(f"MTBF: {mtbf:.1f} hours")
print(f"Failure rate: {failure_rate:.6f} failures/hour")
print(f"Inherent availability: {availability:.4f}")
print(f"100-hour exponential reliability: {reliability:.6f}")
print(f"100-hour Weibull CDF: {weibull_probability:.6f}")
print(f"100-hour Weibull PDF: {weibull_density:.6f}")
print(f"100-hour Weibull hazard: {weibull_hazard_rate:.6f}")
```

Run the checked-in example:

```bash
python examples/reliability_example.py
```

The legacy `tools.analysis.reliability_basics` interface remains available:

```python
from tools.analysis.reliability_basics.reliability import (
    basic_availability,
    failure_rate,
    mean_time_between_failures,
)
```

`mean_time_between_failures` retains its legacy behavior of returning `None`
when the failure count is zero. `mtbf_hours` raises `ValueError` for the same
case because a finite MTBF cannot be computed from zero observed failures.

## Project structure

```text
aviation-engineering-toolkit/
├── examples/
│   └── reliability_example.py
├── tests/
│   └── test_reliability_basics.py
├── aviation_engineering_toolkit/
│   └── analysis/
│       ├── aerospace/
│       ├── maintenance/
│       ├── reliability_basics/
│       └── numerics.py
├── tools/
│   └── analysis/
│       └── reliability_basics/
│           ├── __init__.py
│           ├── metrics.py
│           ├── reliability.py
│           └── tests/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
├── docs/
│   └── api.md
└── pyproject.toml
```

## Testing and quality checks

Install development dependencies, then run:

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m compileall -q tools tests examples
python -m build
python -m mkdocs build --strict
```

CI runs the same test, lint, and compilation checks across Python 3.11, 3.12,
3.13, and 3.14. It also publishes a single aggregate `CI success` status so
repository rulesets can require one stable check without listing every matrix
job.

The test suite covers valid inputs, invalid inputs, boundaries, numerical
properties, and package exports. A passing test suite verifies software
behavior only; it does not validate an engineering model for an aircraft or
system.

On Python 3.14, CI measures branch coverage across the public and compatibility
packages and requires at least 89 percent:

```bash
python -m pytest --cov=aviation_engineering_toolkit --cov=tools \
  --cov-report=term-missing --cov-fail-under=89
```

Release tags trigger validation only. They build and inspect distributions,
verify version consistency, and test wheel and source-distribution installation;
they do not publish packages or create releases.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, test
requirements, engineering-change expectations, and pull request guidance.
See [docs/contributor-guide.md](docs/contributor-guide.md) for a quick-start
contributor workflow.
See [docs/triage.md](docs/triage.md) and
[docs/branching.md](docs/branching.md) for issue ownership and branch guidance.
See [docs/api.md](docs/api.md) for the public API reference.
See [docs/api-policy.md](docs/api-policy.md) for compatibility and
deprecation policy.
See [SUPPORT.md](SUPPORT.md) for supported versions and environments.
See [docs/validation.md](docs/validation.md) for the engineering validation
register.
The public API inventory is recorded in
[api-inventory.json](api-inventory.json).

Open issues are the preferred place to propose work or identify a contributor
task. Good first issues are intended for small, well-scoped changes with clear
acceptance criteria.

Contributions must not include confidential aircraft records, customer data,
personal data, credentials, or proprietary technical documentation.

## Security

Report vulnerabilities privately using the process in
[SECURITY.md](SECURITY.md). Do not publish sensitive vulnerability details in
public issues.

## Regulatory and operational limitations

This project is independent and is not affiliated with or approved by EASA,
FAA, ICAO, or another aviation authority. It does not contain approved
maintenance data, approved maintenance procedures, regulatory requirements,
or authority-approved engineering instructions.

Users are responsible for determining whether a reference implementation is
appropriate for their intended use. Operational application requires
independent engineering review, validation against applicable approved data,
and compliance with applicable organizational and regulatory processes.

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).
