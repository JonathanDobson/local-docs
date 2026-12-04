---
title: Ascend
---

# Ascend

Ascend.io is a data automation platform for building data pipelines.

- **Engine spec module**: `superset.db_engine_specs.ascend`
- **Category**: Other Databases
- **Tags**: Cloud Data Warehouses, Analytical Databases, Hosted Open Source
- **Feature score**: 38 / 201

## Homepage url

```
https://www.ascend.io/
```

## Pypi packages

- impyla

## Connection string

```
ascend://{username}:{password}@{hostname}:{port}/{database}?auth_mechanism=PLAIN;use_ssl=true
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
