# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project follows semantic versioning for its public Python API.

## [Unreleased]

### Added

- Primary `aviation_engineering_toolkit` package namespace.
- Reliability block-diagram, Weibull CDF/PDF/hazard functions.
- Maintenance tracking and performance indicators.
- Aerospace units, atmosphere, airspeed, performance, flight-mechanics, and
  propulsion reference calculations.
- Shared numerical validation and stability helpers.
- API reference and 85 percent branch coverage gate.

### Deprecated

- Legacy reliability aliases `mean_time_between_failures`, `failure_rate`,
  `basic_availability`, and `summary_stats`; use the documented replacements.

### Compatibility

- The existing `tools.analysis` namespace remains available as a compatibility
  interface.

## [0.1.0] - 2027-01-01

### Added

- Initial reliability reference calculations and project infrastructure.

[Unreleased]: https://github.com/salehmahamathissene/aviation-engineering-toolkit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/salehmahamathissene/aviation-engineering-toolkit/releases/tag/v0.1.0
