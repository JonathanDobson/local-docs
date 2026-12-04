---
title: TimescaleDB
---

# TimescaleDB

TimescaleDB is an open-source relational database for time-series and analytics, built on PostgreSQL.

- **Engine spec module**: `superset.db_engine_specs.timescaledb`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Open Source
- **Feature score**: 34 / 201

## Homepage url

```
https://www.timescale.com/
```

## Pypi packages

- psycopg2

## Connection string

```
postgresql://{username}:{password}@{host}:{port}/{database}
```

## Default port

5432

## Connection examples

- **Timescale Cloud (SSL required)**
  - connection_string: `postgresql://{username}:{password}@{host}:{port}/{database}?sslmode=require`

## Notes

Uses the PostgreSQL driver. psycopg2 comes bundled with Superset.

## Docs url

```
https://docs.timescale.com/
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
