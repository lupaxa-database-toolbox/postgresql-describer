"""Text table formatting."""

from __future__ import annotations

from lupaxa.postgresql_describer.text_table import format_text_table


def test_format_text_table_aligns_columns() -> None:
    text = format_text_table(["Field", "Type"], [["id", "integer"], ["name", "character varying"]])
    lines = text.splitlines()
    assert lines[0].startswith("Field")
    assert "-+-" in lines[1]
    assert "id" in lines[2]
