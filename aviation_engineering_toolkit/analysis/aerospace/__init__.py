"""Public aerospace engineering namespace."""

from tools.analysis import aerospace as _aerospace

globals().update(
    {name: getattr(_aerospace, name) for name in _aerospace.__all__}
)
__all__ = list(_aerospace.__all__)
