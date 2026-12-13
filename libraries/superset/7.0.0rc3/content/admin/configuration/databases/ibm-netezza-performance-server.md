---
title: IBM Netezza Performance Server
---

# IBM Netezza Performance Server

IBM Netezza Performance Server is a data warehouse appliance.

- **Engine spec module**: `superset.db_engine_specs.netezza`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Proprietary
- **Feature score**: 28 / 201

## Homepage url

```
https://www.ibm.com/products/netezza
```

## Pypi packages

- nzalchemy

## Connection string

```
netezza+nzpy://{username}:{password}@{hostname}:{port}/{database}
```

## Default port

5480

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
