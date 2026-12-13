---
title: Databend
---

# Databend

Databend is a modern cloud-native data warehouse with instant elasticity and pay-as-you-go pricing. Built in Rust for high performance.

- **Engine spec module**: `superset.db_engine_specs.databend`
- **Category**: Other Databases
- **Tags**: Cloud Data Warehouses, Analytical Databases, Proprietary
- **Feature score**: 51 / 201

## Homepage url

```
https://www.databend.com/
```

## Pypi packages

- databend-sqlalchemy

## Connection string

```
databend://{username}:{password}@{host}:{port}/{database}?secure=true
```

## Default port

443

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: Databend host
- **port**: Databend port (default 443 for HTTPS)
- **database**: Database name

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

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
