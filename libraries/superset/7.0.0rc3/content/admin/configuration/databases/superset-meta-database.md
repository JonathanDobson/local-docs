---
title: Superset meta database
---

# Superset meta database

Superset meta database is an experimental feature that enables querying across multiple configured databases using a single connection.

- **Engine spec module**: `superset.db_engine_specs.superset`
- **Category**: Other Databases
- **Tags**: Other Databases
- **Feature score**: 31 / 201

## Homepage url

```
https://superset.apache.org/
```

## Connection string

```
superset://
```

## Notes

This is an internal Superset feature. Enable with ENABLE_SUPERSET_META_DB feature flag. Allows cross-database queries using virtual tables.

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | no |
| catalog | no |
| dynamic catalog | no |
| ssh tunneling | no |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HALF_HOUR, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, QUARTER_YEAR, YEAR
