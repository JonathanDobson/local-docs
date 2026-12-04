---
title: MongoDB
---

# MongoDB

MongoDB is a document-oriented, operational NoSQL database.

- **Engine spec module**: `superset.db_engine_specs.mongodb`
- **Category**: Other Databases
- **Tags**: Search & NoSQL, Proprietary
- **Feature score**: 32 / 201

## Homepage url

```
https://www.mongodb.com/
```

## Pypi packages

- pymongosql

## Connection string

```
mongodb://{username}:{password}@{host}:{port}/{database}?mode=superset
```

## Parameters

- **username**: Username for MongoDB
- **password**: Password for MongoDB
- **host**: MongoDB host
- **port**: MongoDB port
- **database**: Database name

## Drivers

- **MongoDB Atlas Cloud**
  - pypi_package: pymongosql
  - connection_string: `mongodb+srv://{username}:{password}@{host}/{database}?mode=superset`
  - notes: For MongoDB Atlas cloud service.
  - is_recommended: True
- **MongoDB Cluster**
  - pypi_package: pymongosql
  - connection_string: `mongodb://{username}:{password}@{host}:{port}/{database}?mode=superset`
  - is_recommended: False
  - notes: For self-hosted MongoDB instances.

## Notes

Uses PartiQL for SQL queries. Requires mode=superset parameter.

## Docs url

```
https://github.com/passren/PyMongoSQL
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, YEAR
