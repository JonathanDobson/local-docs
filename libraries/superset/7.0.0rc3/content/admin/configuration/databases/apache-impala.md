---
title: Apache Impala
---

# Apache Impala

Apache Impala is an open-source massively parallel processing SQL query engine.

- **Engine spec module**: `superset.db_engine_specs.impala`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Query Engines, Open Source
- **Feature score**: 37 / 201

## Homepage url

```
https://impala.apache.org/
```

## Pypi packages

- impyla

## Connection string

```
impala://{hostname}:{port}/{database}
```

## Default port

21050

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | no |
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

**Time grains**: MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
