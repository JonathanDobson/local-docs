---
title: ClickHouse
---

# ClickHouse

ClickHouse is an open-source column-oriented database for real-time analytics using SQL. It's known for extremely fast query performance on large datasets.

- **Engine spec module**: `superset.db_engine_specs.clickhouse`
- **Category**: Analytical Databases
- **Tags**: Analytical Databases, Open Source
- **Feature score**: 61 / 201

## Homepage url

```
https://clickhouse.com/
```

## Pypi packages

- clickhouse-connect>=0.13.0

## Connection string

```
clickhousedb://{username}:{password}@{host}:{port}/{database}
```

## Default port

8123

## Drivers

- **clickhouse-connect (Recommended)**
  - pypi_package: clickhouse-connect>=0.13.0
  - connection_string: `clickhousedb://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: True
  - notes: Official ClickHouse Python driver with native protocol support.
- **clickhouse-sqlalchemy (Legacy)**
  - pypi_package: clickhouse-sqlalchemy
  - connection_string: `clickhouse://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: Older driver using HTTP interface. Use clickhouse-connect for new deployments.

## Connection examples

- **Altinity Cloud**
  - connection_string: `clickhousedb://demo:demo@github.demo.trial.altinity.cloud/default?secure=true`
- **Local (no auth, no SSL)**
  - connection_string: `clickhousedb://localhost/default`

## Install instructions

```
echo "clickhouse-connect>=0.13.0" >> ./docker/requirements-local.txt
```

## Compatible databases

- **ClickHouse Cloud**
  - description: ClickHouse Cloud is the official fully-managed cloud service for ClickHouse. It provides automatic scaling, built-in backups, and enterprise security features.
  - homepage_url: `https://clickhouse.cloud/`
  - categories: `["Analytical Databases", "Cloud Data Warehouses", "Hosted Open Source"]`
  - pypi_packages: `["clickhouse-connect>=0.13.0"]`
  - connection_string: `clickhousedb://{username}:{password}@{host}:8443/{database}?secure=true`
  - parameters:
    - **username**: ClickHouse Cloud username
    - **password**: ClickHouse Cloud password
    - **host**: Your ClickHouse Cloud hostname
    - **database**: Database name (default)
  - docs_url: `https://clickhouse.com/docs/en/cloud`
- **Altinity.Cloud**
  - description: Altinity.Cloud is a managed ClickHouse service providing Kubernetes-native deployments with enterprise support.
  - homepage_url: `https://altinity.cloud/`
  - categories: `["Analytical Databases", "Cloud Data Warehouses", "Hosted Open Source"]`
  - pypi_packages: `["clickhouse-connect>=0.13.0"]`
  - connection_string: `clickhousedb://{username}:{password}@{host}/{database}?secure=true`
  - docs_url: `https://docs.altinity.com/`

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
| file upload | no |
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

**Time grains**: MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
