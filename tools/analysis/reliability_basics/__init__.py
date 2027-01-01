"""Reference reliability calculations for educational and research use.

The functions in this package implement simplified reliability models. They
are not approved maintenance data or aircraft airworthiness evidence.
"""

from .block_diagrams import (
    parallel_system_reliability,
    series_system_reliability,
)
from .metrics import (
    exponential_reliability,
    failure_rate_per_hour,
    inherent_availability,
    mtbf_hours,
    weibull_cdf,
    weibull_hazard,
    weibull_pdf,
    weibull_reliability,
)
from .reliability import (
    basic_availability,
    failure_rate,
    mean_time_between_failures,
    summary_stats,
)

__all__ = [
    "basic_availability",
    "exponential_reliability",
    "failure_rate",
    "failure_rate_per_hour",
    "inherent_availability",
    "mean_time_between_failures",
    "mtbf_hours",
    "parallel_system_reliability",
    "series_system_reliability",
    "summary_stats",
    "weibull_cdf",
    "weibull_hazard",
    "weibull_pdf",
    "weibull_reliability",
]
