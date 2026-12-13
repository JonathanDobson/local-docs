---
title: Vertica
---

# Vertica

Vertica is a column-oriented analytics database.

- **Engine spec module**: `superset.db_engine_specs.vertica`
- **Category**: Analytical Databases
- **Tags**: Analytical Databases, Proprietary
- **Feature score**: 34 / 201

## Homepage url

```
https://www.vertica.com/
```

## Pypi packages

- sqlalchemy-vertica-python

## Connection string

```
vertica+vertica_python://{username}:{password}@{host}/{database}
```

## Default port

5433

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: localhost, IP address, or hostname (cloud or on-prem)
- **database**: Database name
- **port**: Default 5433

## Notes

Supports load balancer backup host configuration.

## Docs url

```
http://www.vertica.com/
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
