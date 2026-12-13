---
title: Firebird
---

# Firebird

Firebird is an open-source relational database.

- **Engine spec module**: `superset.db_engine_specs.firebird`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 26 / 201

## Homepage url

```
https://firebirdsql.org/
```

## Pypi packages

- sqlalchemy-firebird

## Version requirements

sqlalchemy-firebird>=0.7.0,<0.8

## Connection string

```
firebird+fdb://{username}:{password}@{host}:{port}//{path_to_db_file}
```

## Default port

3050

## Connection examples

- **Local database**
  - connection_string: `firebird+fdb://SYSDBA:masterkey@192.168.86.38:3050//Library/Frameworks/Firebird.framework/Versions/A/Resources/examples/empbuild/employee.fdb`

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
