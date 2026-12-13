---
title: Presto
---

# Presto

Presto is a distributed SQL query engine for big data.

- **Engine spec module**: `superset.db_engine_specs.presto`
- **Category**: Query Engines
- **Tags**: Query Engines, Open Source
- **Feature score**: 159 / 201

## Homepage url

```
https://prestodb.io/
```

## Pypi packages

- pyhive

## Install instructions

```
pip install "apache-superset[presto]"
```

## Version requirements

PyHive 0.7.0 or later is required for SQLAlchemy 2. PyHive 0.6.5 imports the removed sqlalchemy.databases module.

## Connection string

```
presto://{hostname}:{port}/{database}
```

## Default port

8080

## Parameters

- **hostname**: Presto coordinator hostname
- **port**: Presto coordinator port (default 8080)
- **database**: Catalog name

## Drivers

- **PyHive**
  - pypi_package: pyhive
  - connection_string: `presto://{hostname}:{port}/{database}`
  - is_recommended: True

## Custom errors

- **Column not found**
  - regex_name: COLUMN_DOES_NOT_EXIST_REGEX
  - message_template: We can't seem to resolve the column "%(column_name)s" at line %(location)s.
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`
- **Table not found**
  - regex_name: TABLE_DOES_NOT_EXIST_REGEX
  - message_template: The table "%(table_name)s" does not exist. A valid table must be used to run this query.
  - error_type: TABLE_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1005]`
- **Schema not found**
  - regex_name: SCHEMA_DOES_NOT_EXIST_REGEX
  - message_template: The schema "%(schema_name)s" does not exist. A valid schema must be used to run this query.
  - error_type: SCHEMA_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1016]`
- **Access denied**
  - regex_name: CONNECTION_ACCESS_DENIED_REGEX
  - message_template: Either the username "%(username)s" or the password is incorrect.
  - error_type: CONNECTION_ACCESS_DENIED_ERROR
  - category: Authentication
  - issue_codes: `[1014, 1015]`
- **Invalid hostname**
  - regex_name: CONNECTION_INVALID_HOSTNAME_REGEX
  - message_template: The hostname "%(hostname)s" cannot be resolved.
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
- **Host unreachable**
  - regex_name: CONNECTION_HOST_DOWN_REGEX
  - message_template: The host "%(hostname)s" might be down, and can't be reached on port %(port)s.
  - error_type: CONNECTION_HOST_DOWN_ERROR
  - category: Connection
  - issue_codes: `[1009]`
- **Port closed or refused**
  - regex_name: CONNECTION_PORT_CLOSED_REGEX
  - message_template: Port %(port)s on hostname "%(hostname)s" refused the connection.
  - error_type: CONNECTION_PORT_CLOSED_ERROR
  - category: Connection
  - issue_codes: `[1008]`
- **Unknown database**
  - regex_name: CONNECTION_UNKNOWN_DATABASE_ERROR
  - message_template: Unable to connect to catalog named "%(catalog_name)s".
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`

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
| sql validation | yes |
| get metrics | no |
| where latest partition | yes |
| expand data | yes |
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, HALF_HOUR, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, WEEK_ENDING_SATURDAY, WEEK_ENDING_SUNDAY, MONTH, QUARTER, YEAR
