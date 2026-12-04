---
title: Azure Data Explorer (KQL)
---

# Azure Data Explorer (KQL)

- **Engine spec module**: `superset.db_engine_specs.kusto`
- **Category**: Cloud - Azure
- **Feature score**: 40 / 201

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
| sql comments | no |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, YEAR
