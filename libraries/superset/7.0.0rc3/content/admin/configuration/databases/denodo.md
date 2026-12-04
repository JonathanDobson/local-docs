---
title: Denodo
---

# Denodo

Denodo is a data virtualization platform for logical data management.

- **Engine spec module**: `superset.db_engine_specs.denodo`
- **Category**: Other Databases
- **Tags**: Query Engines, Proprietary
- **Feature score**: 27 / 201

## Homepage url

```
https://www.denodo.com/
```

## Pypi packages

- psycopg2

## Connection string

```
denodo://{username}:{password}@{host}:{port}/{database}
```

## Default port

9996

## Parameters

- **username**: Denodo username
- **password**: Denodo password
- **host**: Denodo VDP server hostname
- **port**: ODBC port (default 9996)
- **database**: Virtual database name

## Drivers

- **psycopg2**
  - connection_string: `denodo://{username}:{password}@{host}:{port}/{database}`
  - is_recommended: True
  - notes: Uses PostgreSQL wire protocol.

## Custom errors

- **Invalid username**
  - message_template: Incorrect username or password.
  - error_type: CONNECTION_INVALID_USERNAME_ERROR
  - category: Authentication
  - issue_codes: `[1012]`
  - invalid_fields:
    - username
    - password
- **Access denied**
  - message_template: Please enter a password.
  - error_type: CONNECTION_ACCESS_DENIED_ERROR
  - category: Authentication
  - issue_codes: `[1014, 1015]`
  - invalid_fields:
    - password
- **Invalid hostname**
  - message_template: Hostname "%(hostname)s" cannot be resolved.
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
  - invalid_fields:
    - host
- **Port closed or refused**
  - message_template: Server refused the connection: check hostname and port.
  - error_type: CONNECTION_PORT_CLOSED_ERROR
  - category: Connection
  - issue_codes: `[1008]`
  - invalid_fields:
    - host
    - port
- **Unknown database**
  - message_template: Unable to connect to database "%(database)s"
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`
  - invalid_fields:
    - database
- **Insufficient permissions**
  - message_template: Unable to connect to database "%(database)s": database does not exist or insufficient permissions
  - error_type: CONNECTION_DATABASE_PERMISSIONS_ERROR
  - category: Permissions
  - issue_codes: `[1017]`
  - invalid_fields:
    - database
- **SQL syntax error**
  - message_template: Please check your query for syntax errors at or near "%(err)s". Then, try running your query again.
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`
- **Column not found**
  - message_template: Column "%(column)s" not found in "%(view)s".
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`
- **SQL syntax error**
  - message_template: Invalid aggregation expression.
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`
- **SQL syntax error**
  - message_template: "%(exp)s" is neither an aggregation function nor appears in the GROUP BY clause.
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`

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

**Time grains**: MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
