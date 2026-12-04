---
title: MariaDB
---

# MariaDB

MariaDB is a community-developed fork of MySQL.

- **Engine spec module**: `superset.db_engine_specs.mariadb`
- **Category**: Traditional RDBMS
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 59 / 201

## Homepage url

```
https://mariadb.org/
```

## Pypi packages

- mysqlclient

## Connection string

```
mysql://{username}:{password}@{host}/{database}
```

## Default port

3306

## Notes

Uses the MySQL driver. Fully compatible with MySQL connector.

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
| catalog | no |
| dynamic catalog | no |
| ssh tunneling | yes |
| query cancelation | yes |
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
