---
title: Databricks
---

# Databricks

Databricks is a unified analytics platform built on Apache Spark, providing data engineering, data science, and machine learning capabilities in the cloud. Use the Python Connector for SQL warehouses and clusters.

- **Engine spec module**: `superset.db_engine_specs.databricks`
- **Category**: Cloud Data Warehouses
- **Tags**: Cloud Data Warehouses, Analytical Databases, Hosted Open Source
- **Feature score**: 70 / 201

## Homepage url

```
https://www.databricks.com/
```

## Pypi packages

- apache-superset[databricks]

## Install instructions

```
pip install apache-superset[databricks]
```

## Version requirements

The Databricks extra requires databricks-sqlalchemy 2.x (at least 2.0.1). The 1.x dialect requires SQLAlchemy below 2.

## Connection string

```
databricks://token:{access_token}@{host}:{port}?http_path={http_path}&catalog={catalog}&schema={schema}
```

## Parameters

- **access_token**: Personal access token from Settings > User Settings
- **host**: Server hostname from cluster JDBC/ODBC settings
- **port**: Port (default 443)
- **http_path**: HTTP path from cluster JDBC/ODBC settings

## Drivers

- **Databricks Python Connector (Recommended)**
  - pypi_package: databricks-sql-connector
  - connection_string: `databricks://token:{access_token}@{host}:{port}?http_path={http_path}&catalog={catalog}&schema={schema}`
  - is_recommended: True
  - notes: Official Databricks connector. Best for SQL warehouses and clusters.
- **Hive Connector (Interactive Clusters)**
  - pypi_package: databricks-dbapi[sqlalchemy]
  - connection_string: `databricks+pyhive://token:{access_token}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: For Interactive Clusters. Requires http_path in engine parameters.
- **ODBC (SQL Endpoints)**
  - pypi_package: pyodbc
  - connection_string: `databricks+pyodbc://token:{access_token}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: Requires ODBC driver. For serverless SQL warehouses.
- **databricks-dbapi (Legacy)**
  - pypi_package: databricks-dbapi[sqlalchemy]
  - connection_string: `databricks+connector://token:{access_token}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: Legacy connector. Use Python Connector for new deployments.

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
| catalog | yes |
| dynamic catalog | yes |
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
| custom errors | yes |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
