---
title: Dremio
---

# Dremio

Dremio is a data lakehouse platform for fast, self-service analytics.

- **Engine spec module**: `superset.db_engine_specs.dremio`
- **Category**: Other Databases
- **Tags**: Query Engines, Proprietary
- **Feature score**: 28 / 201

## Homepage url

```
https://www.dremio.com/
```

## Pypi packages

- sqlalchemy_dremio

## Connection string

```
dremio+flight://data.dremio.cloud:443/?Token={token}&UseEncryption=true
```

## Parameters

- **token**: Personal Access Token (PAT) or API token

## Drivers

- **Arrow Flight (Recommended)**
  - pypi_package: sqlalchemy_dremio
  - connection_string: `dremio+flight://data.dremio.cloud:443/?Token={token}&UseEncryption=true`
  - is_recommended: True
- **ODBC**
  - pypi_package: sqlalchemy_dremio
  - connection_string: `dremio+pyodbc://{token}@{host}:31010/dremio`
  - is_recommended: False
  - notes: Requires Dremio ODBC drivers installed.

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
