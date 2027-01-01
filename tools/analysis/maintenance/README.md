# Maintenance Tracking

The maintenance module provides small reference calculations for utilization
and interval planning research.

## API

- `interval_utilization(usage_since_interval_start, interval_limit)`
- `interval_remaining(interval_limit, usage_since_interval_start)`
- `projected_utilization(current_usage, interval_limit, additional_usage)`
- `mean_time_to_repair(total_repair_time, repair_actions)`
- `maintenance_completion_rate(completed_actions, planned_actions)`
- `utilization_ratio(actual_utilization, planned_utilization)`

All values in a calculation must use the same unit. The module does not define
approved maintenance intervals or operational task requirements.

```python
from tools.analysis.maintenance import interval_remaining, interval_utilization

usage = 750.0
interval_limit = 1000.0

print(interval_utilization(usage, interval_limit))
print(interval_remaining(interval_limit, usage))
```

Maintenance indicators are descriptive calculations for reference datasets.
They do not establish operational targets or approved maintenance criteria.
