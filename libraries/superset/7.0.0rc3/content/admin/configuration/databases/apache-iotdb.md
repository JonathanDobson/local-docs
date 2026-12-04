---
title: Apache IoTDB
---

# Apache IoTDB

Apache IoTDB is a time series database designed for IoT data, with efficient storage and query capabilities for massive time series data.

- **Engine spec module**: `superset.db_engine_specs.iotdb`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Time Series Databases, Open Source
- **Feature score**: 20 / 201

## Homepage url

```
https://iotdb.apache.org/
```

## Pypi packages

- apache-iotdb

## Connection string

```
iotdb://{username}:{password}@{hostname}:{port}
```

## Default port

6667

## Parameters

- **username**: Database username (default: root)
- **password**: Database password (default: root)
- **hostname**: IP address or hostname
- **port**: Default 6667

## Notes

The IoTDB SQLAlchemy dialect was written to integrate with Apache Superset. IoTDB uses a hierarchical data model, which is reorganized into a relational model for SQL queries.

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

**Time grains**: none
