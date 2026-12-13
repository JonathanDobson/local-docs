---
title: RisingWave
---

# RisingWave

RisingWave is a distributed streaming database.

- **Engine spec module**: `superset.db_engine_specs.risingwave`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Open Source
- **Feature score**: 94 / 201

## Homepage url

```
https://risingwave.com/
```

## Pypi packages

- sqlalchemy-risingwave

## Connection string

```
risingwave://root@{hostname}:{port}/{database}?sslmode=disable
```

## Default port

4566

## Docs url

```
https://github.com/risingwavelabs/sqlalchemy-risingwave
```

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
| user impersonation | no |
| query cost estimation | yes |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
