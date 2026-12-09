"""PostgreSQL identifier quoting."""

from __future__ import annotations

import pytest

from lupaxa.postgresql_describer.quoting import quote_pg_identifier, validate_pg_identifier


def test_quote_pg_identifier_escapes_embedded_quotes() -> None:
    assert quote_pg_identifier('say"hello') == '"say""hello"'


def test_quote_pg_identifier_wraps_simple_name() -> None:
    assert quote_pg_identifier("users") == '"users"'


def test_validate_pg_identifier_accepts_simple_names() -> None:
    assert validate_pg_identifier("users_2") == "users_2"


def test_validate_pg_identifier_rejects_invalid() -> None:
    with pytest.raises(ValueError, match="Invalid PostgreSQL identifier"):
        validate_pg_identifier("users;drop")
