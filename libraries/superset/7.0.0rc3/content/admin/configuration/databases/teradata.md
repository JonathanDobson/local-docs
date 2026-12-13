---
title: Teradata
---

# Teradata

Teradata is an enterprise data warehouse platform.

- **Engine spec module**: `superset.db_engine_specs.teradata`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 27 / 201

## Homepage url

```
https://www.teradata.com/
```

## Pypi packages

- teradatasqlalchemy

## Connection string

```
teradatasql://{user}:{password}@{host}
```

## Default port

1025

## Drivers

- **teradatasqlalchemy (Recommended)**
  - pypi_package: teradatasqlalchemy
  - connection_string: `teradatasql://{user}:{password}@{host}`
  - is_recommended: True
  - notes: No ODBC drivers required.
- **sqlalchemy-teradata (ODBC)**
  - pypi_package: sqlalchemy-teradata
  - is_recommended: False
  - notes: Requires ODBC driver installation.
  - docs_url: `https://downloads.teradata.com/download/connectivity/odbc-driver/linux`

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

**Time grains**: MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
