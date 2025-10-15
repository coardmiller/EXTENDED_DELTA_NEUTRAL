"""Deprecated compatibility layer for legacy imports.

The project now targets Extended Exchange and the canonical API manager
lives in :mod:`extended_api_manager`.  This module simply re-exports the
new implementation so older scripts importing :mod:`aster_api_manager`
continue to function.
"""

from extended_api_manager import ExtendedApiManager


class AsterApiManager(ExtendedApiManager):
    """Backward compatible alias for :class:`ExtendedApiManager`."""

    pass


__all__ = ["AsterApiManager", "ExtendedApiManager"]
