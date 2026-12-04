---
title: TDengine
---

# TDengine

TDengine is a high-performance time-series database for IoT.

- **Engine spec module**: `superset.db_engine_specs.tdengine`
- **Category**: Other Databases
- **Tags**: Time Series Databases, Open Source
- **Feature score**: 25 / 201

## Homepage url

```
https://tdengine.com/
```

## Pypi packages

- taospy
- taos-ws-py

## Connection string

```
taosws://{user}:{password}@{host}:{port}
```

## Default port

6041

## Connection examples

- **Local connection**
  - connection_string: `taosws://root:taosdata@127.0.0.1:6041`

## Docs url

```
https://www.tdengine.com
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK
