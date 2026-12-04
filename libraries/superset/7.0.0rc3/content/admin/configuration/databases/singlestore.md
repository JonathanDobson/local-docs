---
title: SingleStore
---

# SingleStore

SingleStore is a distributed SQL database for real-time analytics and transactions.

- **Engine spec module**: `superset.db_engine_specs.singlestore`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Proprietary
- **Feature score**: 68 / 201

## Homepage url

```
https://www.singlestore.com/
```

## Pypi packages

- singlestoredb

## Connection string

```
singlestoredb://{username}:{password}@{host}:{port}/{database}
```

## Default port

3306

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: SingleStore host
- **port**: SingleStore port (default 3306)
- **database**: Database name

## Drivers

- **singlestoredb**
  - connection_string: `singlestoredb://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: True

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
| catalog | no |
| dynamic catalog | no |
| ssh tunneling | yes |
| query cancelation | yes |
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
