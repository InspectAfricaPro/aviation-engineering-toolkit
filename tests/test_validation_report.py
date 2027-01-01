import json
from pathlib import Path

from tools.validation_report import build_validation_report, load_reference_fixtures


def test_load_and_build_validation_report():
    fixture_path = (
        Path(__file__).parent / "fixtures" / "reference_calculations.json"
    )
    fixtures = load_reference_fixtures(fixture_path)
    report = build_validation_report(fixtures)

    assert report["fixture_groups"] == sorted(fixtures)
    assert report["fixture_count"] == sum(
        len(value) if isinstance(value, dict) else 1
        for value in fixtures.values()
    )
    assert report["status"] == "fixture-backed validation available"


def test_validation_report_is_json_serializable():
    report = build_validation_report({"example": {"value": 1}})

    assert json.loads(json.dumps(report)) == report
