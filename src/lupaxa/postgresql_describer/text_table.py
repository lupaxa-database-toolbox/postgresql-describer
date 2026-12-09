"""Simple fixed-width text table formatting."""

from __future__ import annotations

from collections.abc import Sequence


def format_text_table(headers: Sequence[str], rows: list[list[object]]) -> str:
    """Format headers and rows as a plain text table."""
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    separator = "-+-".join("-" * width for width in widths)

    def format_row(cells: Sequence[object]) -> str:
        return " | ".join(str(cell).ljust(widths[index]) for index, cell in enumerate(cells))

    lines = [format_row(headers), separator]
    lines.extend(format_row(row) for row in rows)
    return "\n".join(lines)
