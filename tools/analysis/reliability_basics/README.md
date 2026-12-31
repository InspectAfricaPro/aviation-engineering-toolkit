# Reliability Basics

Simple reference implementations of common reliability metrics used in aviation maintenance research.

## Functions

- `mean_time_between_failures(operating_hours, number_of_failures)`
- `failure_rate(operating_hours, number_of_failures)`
- `basic_availability(mtbf, mttr)`
- `summary_stats(values)`

## Important Disclaimer

These are educational and research tools only.  
They do **not** constitute approved maintenance data, airworthiness determinations, or regulatory guidance.

## Usage

```python
from reliability import mean_time_between_failures, basic_availability

mtbf = mean_time_between_failures(operating_hours=12000, number_of_failures=6)
print(f"MTBF: {mtbf:.1f} hours")

availability = basic_availability(mtbf=mtbf, mttr=40)
print(f"Availability: {availability:.4f}")
