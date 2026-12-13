---
title: StarRocks
---

# StarRocks

StarRocks is a high-performance analytical database for real-time analytics.

- **Engine spec module**: `superset.db_engine_specs.starrocks`
- **Category**: Analytical Databases
- **Tags**: Analytical Databases, Open Source
- **Feature score**: 89 / 201

## Homepage url

```
https://www.starrocks.io/
```

## Pypi packages

- starrocks

## Connection string

```
starrocks://{username}:{password}@{host}:{port}/{catalog}.{database}
```

## Default port

9030

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: StarRocks FE host
- **port**: Query port (default 9030)
- **catalog**: Catalog name
- **database**: Database name

## Drivers

- **starrocks**
  - connection_string: `starrocks://{username}:{password}@{host}:{port}/{catalog}.{database}`
  - is_recommended: True
- **mysqlclient**
  - connection_string: `mysql://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: MySQL-compatible driver for StarRocks.
- **PyMySQL**
  - pypi_package: pymysql
  - connection_string: `mysql+pymysql://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: False
  - notes: Pure Python MySQL driver, no compilation required.

## Compatible databases

- **CelerData**
  - description: CelerData is a fully-managed cloud analytics service built on StarRocks. It provides instant elasticity, automatic scaling, and enterprise features.
  - homepage_url: `https://celerdata.com/`
  - categories: `["Analytical Databases", "Cloud Data Warehouses", "Hosted Open Source"]`
  - pypi_packages: `["starrocks"]`
  - connection_string: `starrocks://{username}:{password}@{host}:{port}/{catalog}.{database}`
  - parameters:
    - **username**: CelerData username
    - **password**: CelerData password
    - **host**: CelerData cluster endpoint
    - **port**: Query port (default 9030)
    - **catalog**: Catalog name
    - **database**: Database name
  - docs_url: `https://docs.celerdata.com/`

## Custom errors

- **Access denied**
  - regex_name: CONNECTION_ACCESS_DENIED_REGEX
  - message_template: Either the username "%(username)s" or the password is incorrect.
  - error_type: CONNECTION_ACCESS_DENIED_ERROR
  - category: Authentication
  - issue_codes: `[1014, 1015]`
  - invalid_fields:
    - username
    - password
- **Unknown database**
  - regex_name: CONNECTION_UNKNOWN_DATABASE_REGEX
  - message_template: Unable to connect to database "%(database)s".
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`
  - invalid_fields:
    - database

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
| catalog | yes |
| dynamic catalog | yes |
| ssh tunneling | yes |
| query cancelation | yes |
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
