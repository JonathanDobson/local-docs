---
title: SAP HANA
---

# SAP HANA

SAP HANA is an in-memory relational database and application platform.

- **Engine spec module**: `superset.db_engine_specs.hana`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 27 / 201

## Homepage url

```
https://www.sap.com/products/technology-platform/hana.html
```

## Pypi packages

- hdbcli
- sqlalchemy-hana

## Install instructions

```
pip install apache_superset[hana]
```

## Connection string

```
hana://{username}:{password}@{host}:{port}
```

## Default port

30015

## Docs url

```
https://github.com/SAP/sqlalchemy-hana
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, MONTH, QUARTER, YEAR
