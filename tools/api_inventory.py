"""Generate a deterministic public API inventory."""

from __future__ import annotations

import inspect
import json
from pathlib import Path
from typing import Any

from aviation_engineering_toolkit import analysis


def _public_members(module: Any) -> dict[str, str]:
    names = getattr(module, "__all__", [])
    inventory: dict[str, str] = {}
    for name in names:
        member = getattr(module, name)
        if inspect.isfunction(member):
            inventory[name] = str(inspect.signature(member))
        elif inspect.ismodule(member):
            inventory[name] = "module"
        else:
            inventory[name] = type(member).__name__
    return inventory


def build_api_inventory() -> dict[str, Any]:
    """Return public API names and signatures for top-level namespaces."""
    return {
        "analysis": _public_members(analysis),
        "aerospace": _public_members(analysis.aerospace),
        "maintenance": _public_members(analysis.maintenance),
        "numerics": _public_members(analysis.numerics),
        "reliability": _public_members(analysis.reliability_basics),
    }


def write_api_inventory(path: Path) -> None:
    """Write a deterministic, formatted API inventory."""
    path.write_text(
        json.dumps(build_api_inventory(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    write_api_inventory(Path("api-inventory.json"))
