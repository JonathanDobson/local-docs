---
title: Trino
---

# Trino

Trino is a distributed SQL query engine for big data analytics.

- **Engine spec module**: `superset.db_engine_specs.trino`
- **Category**: Query Engines
- **Tags**: Query Engines, Open Source
- **Feature score**: 149 / 201

## Homepage url

```
https://trino.io/
```

## Pypi packages

- trino

## Install instructions

```
pip install "apache-superset[trino]"
```

## Connection string

```
trino://{username}:{password}@{hostname}:{port}/{catalog}
```

## Default port

8080

## Parameters

- **username**: Trino username
- **password**: Trino password (if authentication is enabled)
- **hostname**: Trino coordinator hostname
- **port**: Trino coordinator port (default 8080)
- **catalog**: Catalog name

## Drivers

- **trino**
  - connection_string: `trino://{username}:{password}@{hostname}:{port}/{catalog}`
  - is_recommended: True

## Compatible databases

- **Starburst Galaxy**
  - description: Starburst Galaxy is a fully-managed cloud analytics platform built on Trino. It provides data lake analytics with enterprise security and governance.
  - homepage_url: `https://www.starburst.io/platform/starburst-galaxy/`
  - categories: `["Query Engines", "Cloud Data Warehouses", "Hosted Open Source"]`
  - pypi_packages: `["trino"]`
  - connection_string: `trino://{username}:{password}@{host}:{port}/{catalog}`
  - parameters:
    - **username**: Starburst Galaxy username (email/role)
    - **password**: Starburst Galaxy password or token
    - **host**: Your Galaxy cluster hostname
    - **port**: Port (default 443)
    - **catalog**: Catalog name
  - docs_url: `https://docs.starburst.io/starburst-galaxy/`
- **Starburst Enterprise**
  - description: Starburst Enterprise is a self-managed Trino distribution with enterprise features, security, and support.
  - homepage_url: `https://www.starburst.io/platform/starburst-enterprise/`
  - categories: `["Query Engines", "Hosted Open Source"]`
  - pypi_packages: `["trino"]`
  - connection_string: `trino://{username}:{password}@{hostname}:{port}/{catalog}`
  - docs_url: `https://docs.starburst.io/`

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
| query cost estimation | yes |
| sql validation | no |
| get metrics | no |
| where latest partition | yes |
| expand data | no |
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, HALF_HOUR, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, YEAR
