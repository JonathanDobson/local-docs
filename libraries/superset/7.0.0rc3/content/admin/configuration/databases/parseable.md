---
title: Parseable
---

# Parseable

Parseable is a distributed log analytics database with SQL-like query interface.

- **Engine spec module**: `superset.db_engine_specs.parseable`
- **Category**: Other Databases
- **Tags**: Search & NoSQL, Open Source
- **Feature score**: 28 / 201

## Pypi packages

- sqlalchemy-parseable

## Connection string

```
parseable://{username}:{password}@{hostname}:{port}/{stream_name}
```

## Connection examples

- **Example connection**
  - connection_string: `parseable://admin:admin@demo.parseable.com:443/ingress-nginx`

## Notes

Stream name in URI represents the Parseable logstream to query. Supports HTTP (80) and HTTPS (443).

## Docs url

```
https://www.parseable.io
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
