---
title: Apache DataFusion
---

# Apache DataFusion

DataFusion is a highly performant query engine

- **Engine spec module**: `superset.db_engine_specs.datafusion`
- **Category**: Apache Projects
- **Tags**: Query Engines, Open Source, Apache Projects
- **Feature score**: 24 / 201

## Homepage url

```
https://datafusion.apache.org/
```

## Pypi packages

- flightsql-dbapi

## Connection string

```
datafusion://host:port
```

## Drivers

- **Arrow Flight SQL (Recommended)**
  - pypi_package: flightsql-dbapi
  - connection_string: `datafusion://host:port`
  - is_recommended: True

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
| file upload | no |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
