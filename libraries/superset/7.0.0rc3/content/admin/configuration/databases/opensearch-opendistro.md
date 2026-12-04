---
title: OpenSearch (OpenDistro)
---

# OpenSearch (OpenDistro)

- **Engine spec module**: `superset.db_engine_specs.elasticsearch`
- **Category**: Other Databases
- **Feature score**: 26 / 201

## Connection string

```
engine+driver://user:password@host:port/dbname[?key=value&key=value...]
```

## Supported features

| Feature | Supported |
|---|---|
| joins | no |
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
| sql comments | no |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, MONTH, YEAR
