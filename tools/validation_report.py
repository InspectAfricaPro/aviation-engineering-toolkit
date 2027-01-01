"""Generate a reproducible engineering validation report."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_reference_fixtures(path: Path) -> dict[str, Any]:
    """Load and return JSON reference fixtures."""
    with path.open(encoding="utf-8") as fixture_file:
        return json.load(fixture_file)


def build_validation_report(fixtures: dict[str, Any]) -> dict[str, Any]:
    """Build a deterministic report describing fixture-backed validation."""
    return {
        "fixture_groups": sorted(fixtures),
        "fixture_count": sum(
            len(value) if isinstance(value, dict) else 1
            for value in fixtures.values()
        ),
        "status": "fixture-backed validation available",
    }
