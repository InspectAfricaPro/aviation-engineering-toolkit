"""Simple example using the reliability basics module."""

import sys
sys.path.append("tools/analysis/reliability_basics")

from reliability import mean_time_between_failures, failure_rate, basic_availability

total_hours = 18500
failures = 7
mttr = 28

mtbf = mean_time_between_failures(total_hours, failures)
rate = failure_rate(total_hours, failures)
avail = basic_availability(mtbf, mttr)

print(f"MTBF: {mtbf:.1f} hours")
print(f"Failure rate: {rate:.6f} failures/hour")
print(f"Inherent availability: {avail:.4f}")
