"""Example using the installed public package."""

from aviation_engineering_toolkit.analysis.aerospace import (
    convert_length,
    convert_speed,
    isa_density_kg_per_m3,
    lift_force_n,
    load_factor_from_bank_angle,
    mach_number,
    speed_of_sound_m_per_s,
    thrust_power_w,
    true_airspeed_from_cas,
)
from aviation_engineering_toolkit.analysis.maintenance import (
    interval_remaining,
    interval_utilization,
    maintenance_completion_rate,
    mean_time_to_repair,
)
from aviation_engineering_toolkit.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    parallel_system_reliability,
    series_system_reliability,
    weibull_cdf,
)

total_hours = 18500
failures = 7
mttr = 28

mtbf = mtbf_hours(total_hours, failures)
rate = failure_rate_per_hour(total_hours, failures)
avail = inherent_availability(mtbf, mttr)
probability = exponential_reliability(100.0, rate)
weibull_probability = weibull_cdf(100.0, 1000.0, 2.0)
component_reliabilities = [0.95, 0.90, 0.98]
series_reliability = series_system_reliability(component_reliabilities)
parallel_reliability = parallel_system_reliability(component_reliabilities)
interval_limit = 1000.0
usage_since_interval_start = 750.0
total_repair_time = 36.0
repair_actions = 3
completed_actions = 18
planned_actions = 20

print(f"MTBF: {mtbf:.1f} hours")
print(f"Failure rate: {rate:.6f} failures/hour")
print(f"Inherent availability: {avail:.4f}")
print(f"100-hour exponential reliability: {probability:.6f}")
print(f"100-hour Weibull CDF (eta=1000, beta=2): {weibull_probability:.6f}")
print(f"Series reliability: {series_reliability:.6f}")
print(f"Parallel reliability: {parallel_reliability:.6f}")
print(
    "Interval utilization: "
    f"{interval_utilization(usage_since_interval_start, interval_limit):.4f}"
)
print(
    "Interval remaining: "
    f"{interval_remaining(interval_limit, usage_since_interval_start):.1f}"
)
print(
    "Mean time to repair: "
    f"{mean_time_to_repair(total_repair_time, repair_actions):.1f}"
)
print(
    "Maintenance completion rate: "
    f"{maintenance_completion_rate(completed_actions, planned_actions):.2f}"
)
print(f"1 nautical mile: {convert_length(1.0, 'nmi', 'm'):.1f} m")
print(f"1 knot: {convert_speed(1.0, 'kn', 'm/s'):.3f} m/s")
print(f"ISA density at sea level: {isa_density_kg_per_m3(0.0):.3f} kg/m^3")
print(f"Speed of sound at 288.15 K: {speed_of_sound_m_per_s(288.15):.3f} m/s")
print(f"Mach number at 340.294 m/s: {mach_number(340.294, 288.15):.3f}")
print(
    "TAS from 100 m/s CAS at half sea-level density: "
    f"{true_airspeed_from_cas(100.0, 0.6125):.3f} m/s"
)
print(f"Reference lift force: {lift_force_n(0.5, 1000.0, 20.0):.1f} N")
print(f"Load factor at 60 degrees: {load_factor_from_bank_angle(60.0):.2f}")
print(f"Thrust power at 100 m/s: {thrust_power_w(1000.0, 100.0):.1f} W")
