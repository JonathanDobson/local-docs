---
title: Databricks (legacy)
---

# Databricks (legacy)

- **Engine spec module**: `superset.db_engine_specs.databricks`
- **Category**: Cloud Data Warehouses
- **Feature score**: 70 / 201

## Connection string

```
databricks+connector://token:{access_token}@{host}:{port}/{database_name}
```

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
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
| custom errors | yes |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
