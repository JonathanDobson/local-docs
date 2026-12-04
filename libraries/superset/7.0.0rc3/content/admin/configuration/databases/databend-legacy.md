---
title: Databend (legacy)
---

# Databend (legacy)

- **Engine spec module**: `superset.db_engine_specs.databend`
- **Category**: Other Databases
- **Feature score**: 51 / 201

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
