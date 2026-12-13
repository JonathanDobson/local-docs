---
title: Databricks Interactive Cluster
---

# Databricks Interactive Cluster

Apache Hive is a data warehouse infrastructure built on Hadoop.

- **Engine spec module**: `superset.db_engine_specs.databricks`
- **Category**: Cloud Data Warehouses
- **Tags**: Apache Projects, Query Engines, Open Source
- **Feature score**: 140 / 201

## Homepage url

```
https://hive.apache.org/
```

## Pypi packages

- pyhive

## Connection string

```
hive://hive@{hostname}:{port}/{database}
```

## Default port

10000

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
| expand data | yes |
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | no |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
