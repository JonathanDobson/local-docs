---
title: Cloudflare D1
---

# Cloudflare D1

Cloudflare D1 is a serverless SQLite database.

- **Engine spec module**: `superset.db_engine_specs.d1`
- **Category**: Other Databases
- **Tags**: Cloud Data Warehouses, Traditional RDBMS, Hosted Open Source
- **Feature score**: 31 / 201

## Homepage url

```
https://developers.cloudflare.com/d1/
```

## Pypi packages

- sqlalchemy-d1

## Connection string

```
d1://{cloudflare_account_id}:{cloudflare_api_token}@{cloudflare_d1_database_id}
```

## Parameters

- **cloudflare_account_id**: Cloudflare account ID
- **cloudflare_api_token**: Cloudflare API token
- **cloudflare_d1_database_id**: D1 database ID

## Install instructions

```
pip install "apache-superset[d1]"
```

## Version requirements

sqlalchemy-d1 0.2.0 or later is required for SQLAlchemy 2. sqlalchemy-d1 0.1.0 pins SQLAlchemy below 2.0 and depends on the retired dbapi-d1 package.

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | no |
| catalog | no |
| dynamic catalog | no |
| ssh tunneling | no |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HALF_HOUR, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, QUARTER_YEAR, YEAR
