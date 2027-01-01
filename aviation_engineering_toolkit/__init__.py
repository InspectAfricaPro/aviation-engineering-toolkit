"""Aviation Engineering Toolkit public package."""

from . import analysis
from .reference_data import ISA_REFERENCE, RELIABILITY_REFERENCE, WEIBULL_REFERENCE

__version__ = "0.1.0"

__all__ = [
    "ISA_REFERENCE",
    "RELIABILITY_REFERENCE",
    "WEIBULL_REFERENCE",
    "__version__",
    "analysis",
]
