"""PostgreSQL table describer for the Database Toolbox."""

from __future__ import annotations

from lupaxa.postgresql_describer.describer import DatabaseDescriber
from lupaxa.postgresql_describer.version import __version__, get_version

__all__ = ["DatabaseDescriber", "__version__", "get_version"]
