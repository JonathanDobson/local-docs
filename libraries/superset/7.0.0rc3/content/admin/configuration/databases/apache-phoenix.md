---
title: Apache Phoenix
---

# Apache Phoenix

Apache Phoenix is a relational database layer over Apache HBase, providing low-latency SQL queries over HBase data.

- **Engine spec module**: `superset.db_engine_specs.phoenix`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Analytical Databases, Open Source
- **Feature score**: 28 / 201

## Homepage url

```
https://phoenix.apache.org/
```

## Pypi packages

- phoenixdb

## Connection string

```
phoenix://{hostname}:{port}/
```

## Default port

8765

## Notes

Phoenix provides a SQL interface to Apache HBase. The phoenixdb driver connects via the Phoenix Query Server and supports a subset of SQLAlchemy.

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
