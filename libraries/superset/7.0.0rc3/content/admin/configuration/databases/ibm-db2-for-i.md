---
title: IBM Db2 for i
---

# IBM Db2 for i

IBM Db2 is a family of data management products for enterprise workloads, available on-premises, in containers, and across cloud platforms.

- **Engine spec module**: `superset.db_engine_specs.ibmi`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 38 / 201

## Homepage url

```
https://www.ibm.com/db2
```

## Pypi packages

- ibm_db_sa

## Connection string

```
db2+ibm_db://{username}:{password}@{hostname}:{port}/{database}
```

## Default port

50000

## Drivers

- **ibm_db_sa (with LIMIT)**
  - connection_string: `db2+ibm_db://{username}:{password}@{hostname}:{port}/{database}`
  - is_recommended: True
- **ibm_db_sa (without LIMIT syntax)**
  - connection_string: `ibm_db_sa://{username}:{password}@{hostname}:{port}/{database}`
  - is_recommended: False
  - notes: Use for older DB2 versions without LIMIT [n] syntax. Recommended for SQL Lab.

## Compatible databases

- **IBM Db2 for i (AS/400)**
  - description: Db2 for i is a fully integrated database engine on IBM i (AS/400) systems. Uses a different SQLAlchemy driver optimized for IBM i.
  - homepage_url: `https://www.ibm.com/products/db2-for-i`
  - pypi_packages: `["sqlalchemy-ibmi"]`
  - connection_string: `ibmi://{username}:{password}@{host}/{database}`
  - parameters:
    - **username**: IBM i username
    - **password**: IBM i password
    - **host**: IBM i system host
    - **database**: Library/schema name
  - docs_url: `https://github.com/IBM/sqlalchemy-ibmi`
  - categories: `["Proprietary"]`

## Docs url

```
https://github.com/ibmdb/python-ibmdbsa
```

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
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
