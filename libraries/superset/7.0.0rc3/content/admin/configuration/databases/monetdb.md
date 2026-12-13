---
title: MonetDB
---

# MonetDB

MonetDB is an open-source column-oriented relational database for high-performance analytics.

- **Engine spec module**: `superset.db_engine_specs.monetdb`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 26 / 201

## Homepage url

```
https://www.monetdb.org/
```

## Pypi packages

- sqlalchemy-monetdb
- pymonetdb

## Connection string

```
monetdb://{username}:{password}@{host}:{port}/{database}
```

## Default port

50000

## Parameters

- **username**: Database username (default: monetdb)
- **password**: Database password (default: monetdb)
- **host**: MonetDB server host
- **port**: Default 50000
- **database**: Database name

## Docs url

```
https://www.monetdb.org/documentation/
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, MONTH, YEAR
