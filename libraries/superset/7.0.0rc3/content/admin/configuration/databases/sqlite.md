---
title: SQLite
---

# SQLite

SQLite is a self-contained, serverless SQL database engine.

- **Engine spec module**: `superset.db_engine_specs.sqlite`
- **Category**: Traditional RDBMS
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 41 / 201

## Homepage url

```
https://www.sqlite.org/
```

## Connection string

```
sqlite:///path/to/file.db?check_same_thread=false
```

## Notes

No additional library needed. SQLite is bundled with Python.

## Custom errors

- **Column not found**
  - regex_name: COLUMN_DOES_NOT_EXIST_REGEX
  - message_template: We can't seem to resolve the column "%(column_name)s"
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`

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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HALF_HOUR, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, QUARTER_YEAR, YEAR
