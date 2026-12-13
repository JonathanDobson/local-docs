---
title: Apache Drill
---

# Apache Drill

Apache Drill is a schema-free SQL query engine for Hadoop and NoSQL.

- **Engine spec module**: `superset.db_engine_specs.drill`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Query Engines, Open Source
- **Feature score**: 50 / 201

## Homepage url

```
https://drill.apache.org/
```

## Pypi packages

- sqlalchemy-drill

## Connection string

```
drill+sadrill://{username}:{password}@{host}:{port}/{storage_plugin}?use_ssl=True
```

## Default port

8047

## Drivers

- **SQLAlchemy (REST)**
  - pypi_package: sqlalchemy-drill
  - connection_string: `drill+sadrill://{username}:{password}@{host}:{port}/{storage_plugin}?use_ssl=True`
  - is_recommended: True
- **JDBC**
  - pypi_package: sqlalchemy-drill
  - connection_string: `drill+jdbc://{username}:{password}@{host}:{port}`
  - is_recommended: False
  - notes: Requires Drill JDBC Driver installation.
  - docs_url: `https://drill.apache.org/docs/using-the-jdbc-driver/`
- **ODBC**
  - pypi_package: sqlalchemy-drill
  - is_recommended: False
  - notes: See Apache Drill documentation for ODBC setup.
  - docs_url: `https://drill.apache.org/docs/installing-the-driver-on-linux/`

## Connection examples

- **Local embedded mode**
  - connection_string: `drill+sadrill://localhost:8047/dfs?use_ssl=False`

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

**Time grains**: SECOND, MINUTE, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
