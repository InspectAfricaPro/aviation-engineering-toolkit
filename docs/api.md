# Public API Reference

The primary import namespace is `aviation_engineering_toolkit.analysis`.
The older `tools.analysis` namespace remains available for compatibility.
The API policy applies to symbols documented here and listed in package
`__all__` exports.

## Reliability metrics

```python
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_reliability,
)
```

| Function | Inputs | Result |
|---|---|---|
| `mtbf_hours(operating_hours, failures)` | positive finite hours; non-negative integer failures | operating hours divided by failures; zero failures raise `ValueError` |
| `failure_rate_per_hour(operating_hours, failures)` | positive finite hours; non-negative integer failures | failures divided by operating hours |
| `exponential_reliability(time_hours, failure_rate)` | non-negative finite time and rate | \(\exp(-\lambda t)\) |
| `inherent_availability(mtbf_hours, mttr_hours)` | positive MTBF; non-negative MTTR, matching units | MTBF divided by MTBF plus MTTR |
| `weibull_reliability(time_hours, scale_eta, shape_beta)` | non-negative time; positive scale and shape | two-parameter Weibull reliability |
| `weibull_cdf(time_hours, scale_eta, shape_beta)` | non-negative time; positive scale and shape | Weibull CDF |
| `weibull_pdf(time_hours, scale_eta, shape_beta)` | non-negative time; positive scale and shape | Weibull probability density |
| `weibull_hazard(time_hours, scale_eta, shape_beta)` | non-negative time; positive scale and shape | Weibull hazard rate |

Type errors and range errors follow the function-specific validation described
in [Reliability engineering](reliability.md).

## Reliability block diagrams

| Function | Inputs | Result |
|---|---|---|
| `series_system_reliability(component_reliabilities)` | non-empty iterable of finite reliabilities in `[0, 1]` | product of component reliabilities |
| `parallel_system_reliability(component_reliabilities)` | non-empty iterable of finite reliabilities in `[0, 1]` | `1 - product(1 - R_i)` |

## Maintenance

```python
from aviation_engineering_toolkit.analysis.maintenance import (
    interval_remaining,
    interval_utilization,
    maintenance_completion_rate,
    mean_time_to_repair,
)
```

| Function | Inputs | Result |
|---|---|---|
| `interval_utilization(usage_since_interval_start, interval_limit)` | non-negative usage; positive limit | usage divided by limit |
| `interval_remaining(interval_limit, usage_since_interval_start)` | positive limit; non-negative usage | limit minus usage |
| `projected_utilization(current_usage, interval_limit, additional_usage)` | non-negative usage values; positive limit | projected usage divided by limit |
| `mean_time_to_repair(total_repair_time, repair_actions)` | non-negative time; positive integer actions | repair time divided by actions |
| `maintenance_completion_rate(completed_actions, planned_actions)` | non-negative integers; positive planned actions; completed cannot exceed planned | completed divided by planned |
| `utilization_ratio(actual_utilization, planned_utilization)` | non-negative actual; positive planned | actual divided by planned |

## Aerospace

```python
from aviation_engineering_toolkit.analysis.aerospace import (
    convert_length,
    isa_density_kg_per_m3,
    mach_number,
    wing_loading,
)
```

| Function | Inputs | Result |
|---|---|---|
| `convert_length(value, from_unit, to_unit)` | finite value; supported length units | converted length |
| `convert_speed(value, from_unit, to_unit)` | finite value; supported speed units | converted speed |
| `convert_pressure(value, from_unit, to_unit)` | finite value; supported pressure units | converted pressure |
| `convert_time(value, from_unit, to_unit)` | finite value; supported time units | converted time |
| `convert_temperature(value, from_unit, to_unit)` | finite value; supported temperature units | converted temperature |
| `isa_temperature_k(altitude_m)` | altitude in `[0, 11000]` m | ISA temperature in K |
| `isa_pressure_pa(altitude_m)` | altitude in `[0, 11000]` m | tropospheric ISA pressure in Pa |
| `isa_density_kg_per_m3(altitude_m)` | altitude in `[0, 11000]` m | dry-air density in kg/m³ |
| `dynamic_pressure_pa(density, speed)` | positive density; non-negative speed | \(0.5\rho V^2\) in Pa |
| `speed_of_sound_m_per_s(temperature_k)` | positive static temperature | ideal-gas speed of sound in m/s |
| `mach_number(true_airspeed_m_per_s, temperature_k)` | non-negative TAS; positive temperature | dimensionless Mach number |
| `true_airspeed_from_cas(cas, density)` | non-negative CAS; positive density | incompressible-reference TAS |
| `calibrated_airspeed_from_tas(tas, density)` | non-negative TAS; positive density | incompressible-reference CAS |
| `wing_loading(weight_n, wing_area_m2)` | non-negative weight; positive area | N/m² |
| `power_to_weight(power_w, weight_n)` | non-negative power; positive weight | W/N |
| `lift_force_n(lift_coefficient, dynamic_pressure_pa, wing_area_m2)` | finite coefficient; non-negative q; positive area | lift in N |
| `drag_force_n(drag_coefficient, dynamic_pressure_pa, reference_area_m2)` | finite coefficient; non-negative q; positive area | drag in N |
| `level_flight_lift_required(weight_n)` | non-negative weight | lift in N |
| `load_factor_from_bank_angle(bank_angle_deg)` | bank angle strictly inside -90 to 90 degrees | dimensionless load factor |
| `turn_radius_m(true_airspeed_m_per_s, bank_angle_deg)` | non-negative speed; non-zero bank magnitude below 90 degrees | radius in m |
| `turn_rate_rad_per_s(true_airspeed_m_per_s, bank_angle_deg)` | positive speed; non-zero bank magnitude below 90 degrees | turn rate in rad/s |
| `thrust_power_w(thrust_n, velocity_m_per_s)` | non-negative thrust and velocity | thrust power in W |
| `propulsive_efficiency(thrust_n, aircraft_velocity, jet_velocity)` | non-negative velocities; not both zero | ideal propulsive efficiency |
| `ideal_jet_thrust_n(mass_flow, exhaust_velocity, inlet_velocity)` | non-negative flow and velocities | ideal momentum thrust in N |

These functions are reference calculations and do not constitute flight,
maintenance, certification, or operational guidance.

## Numerical helpers

```python
from aviation_engineering_toolkit.analysis.numerics import (
    approximately_equal,
    linear_interpolate,
    require_finite_real,
    safe_ratio,
)
```

`require_finite_real` and `require_positive` validate numeric inputs.
`safe_ratio` divides finite values with explicit denominator handling,
`approximately_equal` performs tolerance-based comparison, and
`linear_interpolate` performs bounded or explicitly configured interpolation.
Callers should consult the implementation for exact behavior.

## Reference metadata

`aviation_engineering_toolkit.reference_data` provides frozen
`ReferenceMetadata` records for reliability and ISA references, including
formula text, units, assumptions, and source descriptions.

## Legacy compatibility

The `tools.analysis.reliability_basics` namespace remains available.
Legacy names include `mean_time_between_failures`, `failure_rate`,
`basic_availability`, and `summary_stats`. These names emit
`ToolkitDeprecationWarning` and should be replaced with the modern public
names where replacements exist.

See [API policy](api-policy.md) and [Reliability engineering](reliability.md).
