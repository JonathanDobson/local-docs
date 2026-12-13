---
title: Apache Kylin
---

# Apache Kylin

Apache Kylin is an open-source OLAP engine for big data.

- **Engine spec module**: `superset.db_engine_specs.kylin`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Analytical Databases, Open Source
- **Feature score**: 28 / 201

## Homepage url

```
https://kylin.apache.org/
```

## Pypi packages

- kylinpy

## Connection string

```
kylin://{username}:{password}@{hostname}:{port}/{project}?{param1}={value1}&{param2}={value2}
```

## Default port

7070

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
