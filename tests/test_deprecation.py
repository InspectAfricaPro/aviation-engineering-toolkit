import pytest

from tools.analysis.reliability_basics.reliability import (
    basic_availability,
    failure_rate,
    mean_time_between_failures,
    summary_stats,
)
from tools.deprecation import ToolkitDeprecationWarning


@pytest.mark.parametrize(
    ("function", "arguments", "replacement"),
    [
        (
            mean_time_between_failures,
            (100.0, 2),
            "mtbf_hours",
        ),
        (
            failure_rate,
            (100.0, 2),
            "failure_rate_per_hour",
        ),
        (
            basic_availability,
            (90.0, 10.0),
            "inherent_availability",
        ),
        (
            summary_stats,
            ([1.0, 2.0],),
            "dedicated numerical statistics helpers",
        ),
    ],
)
def test_legacy_reliability_aliases_warn(function, arguments, replacement):
    with pytest.warns(ToolkitDeprecationWarning, match=replacement):
        function(*arguments)
