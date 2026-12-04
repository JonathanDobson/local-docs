---
title: Apache Pinot
---

# Apache Pinot

Apache Pinot is a real-time distributed OLAP datastore.

- **Engine spec module**: `superset.db_engine_specs.pinot`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Time Series Databases, Open Source
- **Feature score**: 32 / 201

## Homepage url

```
https://pinot.apache.org/
```

## Pypi packages

- pinotdb

## Version requirements

The Pinot extra requires pinotdb[sqlalchemy]>=8.0.0,<10.0.0. Earlier releases declare SQLAlchemy below 2 in their SQLAlchemy extra.

## Connection string

```
pinot+http://{broker_host}:{broker_port}/query?controller=http://{controller_host}:{controller_port}/
```

## Default port

8099

## Connection examples

- **With authentication**
  - connection_string: `pinot://{username}:{password}@{broker_host}:{broker_port}/query/sql?controller=http://{controller_host}:{controller_port}/verify_ssl=true`

## Engine parameters

- **Multi-stage Query Engine**
  - description: Enable for Explore view, joins, window functions
  - json: `{"connect_args": {"use_multistage_engine": "true"}}`
  - docs_url: `https://docs.pinot.apache.org/reference/multi-stage-engine`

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
| alias in select | no |
| alias in orderby | no |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
