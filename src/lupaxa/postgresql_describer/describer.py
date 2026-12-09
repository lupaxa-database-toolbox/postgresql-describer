"""Describe PostgreSQL table structures."""

from __future__ import annotations

import sys
from typing import TextIO

import psycopg

from lupaxa.postgresql_describer.quoting import validate_pg_identifier
from lupaxa.postgresql_describer.text_table import format_text_table

_COLUMN_QUERY = """
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_schema = 'public' AND table_name = %s
ORDER BY ordinal_position
"""

_LIST_TABLES_QUERY = """
SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name
"""


class DatabaseDescriber:
    """Connect to PostgreSQL and print table column metadata."""

    def __init__(
        self,
        *,
        username: str,
        password: str,
        database: str,
        hostname: str,
        port: int = 5432,
        output: str | None = None,
        tables: str | None = None,
    ) -> None:
        self._dbname = database
        self._user = username
        self._password = password
        self._host = hostname
        self._port = port
        self._output_path = output
        self._table_names = [name.strip() for name in tables.split(",")] if tables else None
        self._connection: psycopg.Connection | None = None

    def _connect(self) -> psycopg.Connection:
        try:
            return psycopg.connect(
                dbname=self._dbname,
                user=self._user,
                password=self._password,
                host=self._host,
                port=self._port,
            )
        except psycopg.Error as err:
            print(f"Error: {err}", file=sys.stderr)
            raise SystemExit(1) from err

    def _resolve_tables(self, cursor: psycopg.Cursor) -> list[str]:
        if self._table_names is not None:
            return [validate_pg_identifier(name) for name in self._table_names]
        cursor.execute(_LIST_TABLES_QUERY)
        return [row[0] for row in cursor.fetchall()]

    def _describe_table(self, cursor: psycopg.Cursor, table: str) -> str:
        validate_pg_identifier(table)
        cursor.execute(_COLUMN_QUERY, (table,))
        rows = cursor.fetchall()
        table_rows = [[row[0], row[1], row[2], row[3] if row[3] is not None else ""] for row in rows]
        return format_text_table(["Field", "Type", "Null", "Default"], table_rows)

    def _write_output(self, stream: TextIO, tables: list[str], cursor: psycopg.Cursor) -> None:
        for table in tables:
            stream.write(f"\nTable: {table}\n")
            stream.write(self._describe_table(cursor, table))
            stream.write("\n")

    def display_description(self) -> None:
        """Print or write table descriptions."""
        self._connection = self._connect()
        try:
            with self._connection.cursor() as cursor:
                tables = self._resolve_tables(cursor)
                if self._output_path:
                    with open(self._output_path, "w", encoding="utf-8") as outfile:
                        self._write_output(outfile, tables, cursor)
                else:
                    self._write_output(sys.stdout, tables, cursor)
        finally:
            self._connection.close()
            self._connection = None
