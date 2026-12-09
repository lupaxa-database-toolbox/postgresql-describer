"""PostgreSQL identifier quoting helpers."""

from __future__ import annotations

import re

_VALID_IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def quote_pg_identifier(identifier: str) -> str:
    """Return a double-quoted PostgreSQL identifier."""
    escaped = identifier.replace('"', '""')
    return f'"{escaped}"'


def validate_pg_identifier(identifier: str) -> str:
    """Reject identifiers that are not simple unquoted PostgreSQL names."""
    if not _VALID_IDENT.match(identifier):
        raise ValueError(f"Invalid PostgreSQL identifier: {identifier!r}")
    return identifier
