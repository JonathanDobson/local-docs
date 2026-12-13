---
title: Shillelagh
---

# Shillelagh

Shillelagh is a Python library that allows querying many data sources using SQL, including Google Sheets, CSV files, and APIs.

- **Engine spec module**: `superset.db_engine_specs.shillelagh`
- **Category**: Other Databases
- **Tags**: Other Databases, Open Source
- **Feature score**: 41 / 201

## Homepage url

```
https://shillelagh.readthedocs.io/
```

## Pypi packages

- shillelagh[gsheetsapi]

## Connection string

```
shillelagh://
```

## Notes

Shillelagh uses virtual tables to query external data sources. Google Sheets requires OAuth credentials configured.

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
