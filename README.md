<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">PostgreSQL Describer</h1>

PostgreSQL Describer prints the column layout of tables in the `public` schema. Each table is a text table of field, data type, nullability, and default.

The PyPI name is `lupaxa-postgresql-describer`. The import path is `lupaxa.postgresql_describer`. The console script is `postgresql-describer`.

## Install

```bash
pip install lupaxa-postgresql-describer
```

Requires Python 3.11 or newer.

## Examples

Describe every table in `public` and print the report. `--port` defaults to `5432`.

```bash
postgresql-describer \
  --username app \
  --password secret \
  --hostname db.example.com \
  --database shop
```

Describe two tables and write the report to a file:

```bash
postgresql-describer \
  --username app \
  --password secret \
  --hostname db.example.com \
  --port 5432 \
  --database shop \
  --tables customers,orders \
  --output schema.txt
```

A report for one table looks like this:

```text
Table: customers

Field | Type                   | Null | Default
------+------------------------+------+--------
id    | integer                | NO   |
email | character varying      | NO   |
name  | character varying      | YES  |
```

Tables outside `public` are not listed. Pass their names with `--tables` only when they live in `public`. Omit `--output` to print to the terminal.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
