---
title: Hologres
---

# Hologres

Alibaba Cloud Hologres is a real-time interactive analytics service, fully compatible with PostgreSQL 11.

- **Engine spec module**: `superset.db_engine_specs.hologres`
- **Category**: Other Databases
- **Tags**: Cloud Data Warehouses, Analytical Databases, Proprietary
- **Feature score**: 34 / 201

## Homepage url

```
https://www.alibabacloud.com/product/hologres
```

## Pypi packages

- psycopg2

## Connection string

```
postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}
```

## Parameters

- **username**: AccessKey ID of your Alibaba Cloud account
- **password**: AccessKey secret of your Alibaba Cloud account
- **host**: Public endpoint of the Hologres instance
- **port**: Port number of the Hologres instance
- **database**: Name of the Hologres database

## Default port

80

## Notes

Uses the PostgreSQL driver. psycopg2 comes bundled with Superset.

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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
