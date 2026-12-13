---
title: Oracle
---

# Oracle

Oracle Database is a multi-model database management system.

- **Engine spec module**: `superset.db_engine_specs.oracle`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 28 / 201

## Homepage url

```
https://www.oracle.com/database/
```

## Pypi packages

- oracledb

## Connection string

```
oracle+oracledb://{username}:{password}@{hostname}:{port}
```

## Default port

1521

## Notes

Previously used cx_Oracle, now uses oracledb.

## Docs url

```
https://python-oracledb.readthedocs.io/en/latest/user_guide/installation.html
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
