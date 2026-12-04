---
title: Exasol
---

# Exasol

Exasol is a high-performance, in-memory, MPP analytical database.

- **Engine spec module**: `superset.db_engine_specs.exasol`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Proprietary
- **Feature score**: 28 / 201

## Homepage url

```
https://www.exasol.com/
```

## Pypi packages

- sqlalchemy-exasol

## Connection string

```
exa+pyodbc://{username}:{password}@{dsn}
```

## Default port

8563

## Parameters

- **username**: Database username
- **password**: Database password
- **dsn**: DSN name configured in odbc.ini

## Drivers

- **pyodbc**
  - pypi_package: sqlalchemy-exasol
  - connection_string: `exa+pyodbc://{username}:{password}@{dsn}`
  - is_recommended: True
  - notes: Requires ODBC driver and DSN configuration.
- **turbodbc**
  - pypi_package: sqlalchemy-exasol[turbodbc]
  - connection_string: `exa+turbodbc://{username}:{password}@{dsn}`
  - is_recommended: False
  - notes: Faster but requires additional dependencies.
- **websocket**
  - pypi_package: sqlalchemy-exasol[websocket]
  - connection_string: `exa+websocket://{username}:{password}@{host}:{port}/{schema}`
  - is_recommended: False
  - notes: Pure Python, no ODBC required.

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
