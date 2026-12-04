---
title: Firebolt
---

# Firebolt

Firebolt is a cloud data warehouse designed for high-performance analytics.

- **Engine spec module**: `superset.db_engine_specs.firebolt`
- **Category**: Other Databases
- **Tags**: Cloud Data Warehouses, Analytical Databases, Proprietary
- **Feature score**: 28 / 201

## Homepage url

```
https://www.firebolt.io/
```

## Pypi packages

- firebolt-sqlalchemy

## Connection string

```
firebolt://{client_id}:{client_secret}@{database}/{engine_name}?account_name={account_name}
```

## Parameters

- **client_id**: Service account client ID
- **client_secret**: Service account client secret
- **database**: Database name
- **engine_name**: Engine name
- **account_name**: Account name

## Drivers

- **firebolt-sqlalchemy**
  - connection_string: `firebolt://{client_id}:{client_secret}@{database}/{engine_name}?account_name={account_name}`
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
