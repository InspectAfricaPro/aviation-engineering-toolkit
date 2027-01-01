"""Standard deprecation warning helpers."""

from __future__ import annotations

import warnings


class ToolkitDeprecationWarning(DeprecationWarning):
    """Warning emitted for deprecated Toolkit APIs."""


def warn_deprecated(
    name: str,
    replacement: str,
    removal_version: str,
) -> None:
    """Emit a deprecation warning for a public compatibility alias."""
    warnings.warn(
        (
            f"{name} is deprecated and will be removed in "
            f"{removal_version}; use {replacement} instead."
        ),
        ToolkitDeprecationWarning,
        stacklevel=3,
    )
