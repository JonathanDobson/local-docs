---
title: DuckDB
---

# DuckDB

DuckDB is an in-process OLAP database designed for fast analytical queries on local data. Supports CSV, Parquet, JSON, and many other file formats.

- **Engine spec module**: `superset.db_engine_specs.duckdb`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Open Source
- **Feature score**: 38 / 201

## Homepage url

```
https://duckdb.org/
```

## Pypi packages

- duckdb-engine

## Connection string

```
duckdb:////path/to/duck.db
```

## Drivers

- **duckdb-engine**
  - connection_string: `duckdb:////path/to/duck.db`
  - is_recommended: True

## Notes

DuckDB supports both local file and in-memory databases. Use `:memory:` for in-memory database.

## Compatible databases

- **MotherDuck**
  - description: MotherDuck is a serverless cloud analytics platform built on DuckDB, offering collaborative data sharing and cloud-native scalability.
  - homepage_url: `https://motherduck.com/`
  - pypi_packages: `["duckdb", "duckdb-engine"]`
  - connection_string: `duckdb:///md:{database}?motherduck_token={token}`
  - parameters:
    - **database**: MotherDuck database name
    - **motherduck_token**: Service token from MotherDuck dashboard
  - notes: Cloud-hosted DuckDB with collaboration features.
  - categories: `["Hosted Open Source"]`

## Custom errors

- **Column not found**
  - regex_name: COLUMN_DOES_NOT_EXIST_REGEX
  - message_template: We can't seem to resolve the column "%(column_name)s"
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | no |
| catalog | no |
| dynamic catalog | no |
| ssh tunneling | yes |
| query cancelation | no |
| file upload | yes |
| user impersonation | no |
| query cost estimation | no |
| sql validation | no |
| get metrics | no |
| where latest partition | no |
| expand data | no |
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
