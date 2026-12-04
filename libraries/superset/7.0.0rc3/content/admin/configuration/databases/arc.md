---
title: Arc
---

# Arc

Arc is a data platform with multiple connection options.

- **Engine spec module**: `superset.db_engine_specs.arc`
- **Category**: Other Databases
- **Tags**: Other Databases, Proprietary
- **Feature score**: 28 / 201

## Pypi packages

- arc-superset-arrow

## Connection string

```
arc+arrow://{api_key}@{hostname}:{port}/{database}
```

## Parameters

- **api_key**: Arc API key
- **hostname**: Arc hostname
- **port**: Arc port
- **database**: Database name

## Drivers

- **Apache Arrow (Recommended)**
  - pypi_package: arc-superset-arrow
  - connection_string: `arc+arrow://{api_key}@{hostname}:{port}/{database}`
  - is_recommended: True
  - notes: Recommended for production. Provides 3-5x better performance using Apache Arrow IPC.
- **JSON**
  - pypi_package: arc-superset-dialect
  - connection_string: `arc+json://{api_key}@{hostname}:{port}/{database}`
  - is_recommended: False

## Notes

Arc supports multiple databases (schemas) within a single instance. Each Arc database appears as a schema in SQL Lab.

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
