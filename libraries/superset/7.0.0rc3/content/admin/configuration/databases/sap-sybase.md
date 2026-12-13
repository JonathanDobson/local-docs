---
title: SAP Sybase
---

# SAP Sybase

SAP ASE (formerly Sybase) is an enterprise relational database.

- **Engine spec module**: `superset.db_engine_specs.sybase`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 44 / 201

## Homepage url

```
https://www.sap.com/products/technology-platform/sybase-ase.html
```

## Pypi packages

- sqlalchemy-sybase
- pyodbc

## Connection string

```
sybase+pyodbc://{username}:{password}@{dsn}
```

## Parameters

- **username**: Database username
- **password**: Database password
- **dsn**: ODBC Data Source Name configured for SAP ASE

## Notes

Requires SAP ASE ODBC driver installed and configured as a DSN.

## Docs url

```
https://help.sap.com/docs/SAP_ASE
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
| cte in subquery | no |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
