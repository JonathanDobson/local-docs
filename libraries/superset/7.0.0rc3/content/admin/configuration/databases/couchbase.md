---
title: Couchbase
---

# Couchbase

Couchbase is a distributed NoSQL document database with SQL++ support.

- **Engine spec module**: `superset.db_engine_specs.couchbase`
- **Category**: Search & NoSQL
- **Tags**: Search & NoSQL, Open Source
- **Feature score**: 27 / 201

## Homepage url

```
https://www.couchbase.com/
```

## Pypi packages

- couchbase-sqlalchemy

## Connection string

```
couchbase://{username}:{password}@{host}:{port}?ssl=true
```

## Default port

8091

## Parameters

- **username**: Couchbase username
- **password**: Couchbase password
- **host**: Couchbase host or connection string for cloud
- **port**: Couchbase port (default 8091)
- **database**: Couchbase database/bucket name

## Drivers

- **couchbase-sqlalchemy**
  - connection_string: `couchbase://{username}:{password}@{host}:{port}?ssl=true`
  - is_recommended: True

## Supported features

| Feature | Supported |
|---|---|
| joins | no |
| subqueries | no |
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, MONTH, QUARTER, YEAR
