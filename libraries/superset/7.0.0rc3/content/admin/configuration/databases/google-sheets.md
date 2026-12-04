---
title: Google Sheets
---

# Google Sheets

Google Sheets allows querying spreadsheets as SQL tables via shillelagh.

- **Engine spec module**: `superset.db_engine_specs.gsheets`
- **Category**: Cloud - Google
- **Tags**: Cloud - Google, Hosted Open Source
- **Feature score**: 61 / 201

## Homepage url

```
https://www.google.com/sheets/about/
```

## Pypi packages

- shillelagh[gsheetsapi]

## Install instructions

```
pip install "apache-superset[gsheets]"
```

## Connection string

```
gsheets://
```

## Notes

Requires Google service account credentials or OAuth2 authentication. See docs for setup instructions.

## Custom errors

- **SQL syntax error**
  - regex_name: SYNTAX_ERROR_REGEX
  - message_template: Please check your query for syntax errors near "%(server_error)s". Then, try running your query again.
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`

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
| user impersonation | yes |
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
