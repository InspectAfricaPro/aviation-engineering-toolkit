"""Example using the installed reliability basics package."""

from tools.analysis.reliability_basics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
)

total_hours = 18500
failures = 7
mttr = 28

mtbf = mtbf_hours(total_hours, failures)
rate = failure_rate_per_hour(total_hours, failures)
avail = inherent_availability(mtbf, mttr)
probability = exponential_reliability(100.0, rate)

print(f"MTBF: {mtbf:.1f} hours")
print(f"Failure rate: {rate:.6f} failures/hour")
print(f"Inherent availability: {avail:.4f}")
print(f"100-hour exponential reliability: {probability:.6f}")
