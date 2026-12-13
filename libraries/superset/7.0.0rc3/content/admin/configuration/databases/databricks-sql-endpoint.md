---
title: Databricks SQL Endpoint
---

# Databricks SQL Endpoint

- **Engine spec module**: `superset.db_engine_specs.databricks`
- **Category**: Cloud Data Warehouses
- **Feature score**: 30 / 201

## Connection string

```
engine+driver://user:password@host:port/dbname[?key=value&key=value...]
```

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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
