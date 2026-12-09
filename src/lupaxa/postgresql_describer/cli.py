"""Command-line interface for PostgreSQL Describer."""

from __future__ import annotations

import argparse

from lupaxa.postgresql_describer.describer import DatabaseDescriber


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(description="Describe PostgreSQL database tables.")
    parser.add_argument("--username", required=True, help="Username for the PostgreSQL database")
    parser.add_argument("--password", required=True, help="Password for the PostgreSQL database")
    parser.add_argument("--database", required=True, help="Name of the PostgreSQL database")
    parser.add_argument("--hostname", required=True, help="Hostname of the PostgreSQL database server")
    parser.add_argument("--port", type=int, default=5432, help="Port number for the PostgreSQL database server (default: 5432)")
    parser.add_argument("--output", help="Output filename (optional, if not provided will print to screen)")
    parser.add_argument("--tables", help="Comma-separated list of table names to describe (optional, if not provided will describe all tables)")
    return parser


def main() -> None:
    """Run the CLI."""
    args = build_parser().parse_args()
    describer = DatabaseDescriber(
        username=args.username,
        password=args.password,
        database=args.database,
        hostname=args.hostname,
        port=args.port,
        output=args.output,
        tables=args.tables,
    )
    describer.display_description()


if __name__ == "__main__":
    main()
