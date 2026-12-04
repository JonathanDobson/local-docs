---
title: MotherDuck
---

# MotherDuck

MotherDuck is a serverless cloud analytics platform built on DuckDB. It combines the simplicity of DuckDB with cloud-scale data sharing and collaboration.

- **Engine spec module**: `superset.db_engine_specs.duckdb`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Cloud Data Warehouses, Hosted Open Source
- **Feature score**: 58 / 201

## Homepage url

```
https://motherduck.com/
```

## Pypi packages

- duckdb
- duckdb-engine

## Connection string

```
duckdb:///md:{database}?motherduck_token={token}
```

## Parameters

- **database**: MotherDuck database name
- **token**: Service token from MotherDuck dashboard

## Docs url

```
https://motherduck.com/docs/getting-started/
```

## Drivers

- **duckdb-engine**
  - connection_string: `duckdb:///md:{database}?motherduck_token={token}`
  - is_recommended: True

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
| catalog | yes |
| dynamic catalog | yes |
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
