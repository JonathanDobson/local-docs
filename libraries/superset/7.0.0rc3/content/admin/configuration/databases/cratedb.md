---
title: CrateDB
---

# CrateDB

CrateDB is a distributed SQL database for machine data and IoT workloads.

- **Engine spec module**: `superset.db_engine_specs.crate`
- **Category**: Other Databases
- **Tags**: Time Series Databases, Open Source
- **Feature score**: 28 / 201

## Homepage url

```
https://cratedb.com
```

## Pypi packages

- crate
- sqlalchemy-cratedb

## Connection string

```
crate://{host}:{port}
```

## Default port

4200

## Parameters

- **host**: CrateDB host
- **port**: CrateDB HTTP port (default 4200)

## Drivers

- **crate**
  - pypi_package: sqlalchemy-cratedb
  - connection_string: `crate://{host}:{port}`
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
