---
title: Ocient
---

# Ocient

Ocient is a hyperscale data analytics database.

- **Engine spec module**: `superset.db_engine_specs.ocient`
- **Category**: Other Databases
- **Tags**: Analytical Databases, Proprietary
- **Feature score**: 38 / 201

## Pypi packages

- sqlalchemy-ocient

## Connection string

```
ocient://{username}:{password}@{host}:{port}/{database}
```

## Install instructions

```
pip install sqlalchemy-ocient
```

## Custom errors

- **Invalid username**
  - regex_name: CONNECTION_INVALID_USERNAME_REGEX
  - message_template: The username "%(username)s" does not exist.
  - error_type: CONNECTION_INVALID_USERNAME_ERROR
  - category: Authentication
  - issue_codes: `[1012]`
- **Invalid password**
  - regex_name: CONNECTION_INVALID_PASSWORD_REGEX
  - message_template: The user/password combination is not valid (Incorrect password for user).
  - error_type: CONNECTION_INVALID_PASSWORD_ERROR
  - category: Authentication
  - issue_codes: `[1013]`
- **Unknown database**
  - regex_name: CONNECTION_UNKNOWN_DATABASE_REGEX
  - message_template: Could not connect to database: "%(database)s"
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`
- **Invalid hostname**
  - regex_name: CONNECTION_INVALID_HOSTNAME_REGEX
  - message_template: Could not resolve hostname: "%(host)s".
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
- **CONNECTION_INVALID_PORT_ERROR**
  - message_template: Port out of range 0-65535
- **Database engine error**
  - regex_name: INVALID_CONNECTION_STRING_REGEX
  - message_template: `Invalid Connection String: Expecting String of the form 'ocient://user:pass@host:port/database'.`
  - error_type: GENERIC_DB_ENGINE_ERROR
  - category: General
  - issue_codes: `[1002]`
- **SQL syntax error**
  - regex_name: SYNTAX_ERROR_REGEX
  - message_template: Syntax Error: %(qualifier)s input "%(input)s" expecting "%(expected)s
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`
- **Table not found**
  - regex_name: TABLE_DOES_NOT_EXIST_REGEX
  - message_template: Table or View "%(table)s" does not exist.
  - error_type: TABLE_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1005]`
- **Column not found**
  - regex_name: COLUMN_DOES_NOT_EXIST_REGEX
  - message_template: Invalid reference to column: "%(column)s"
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`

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
| cte in subquery | no |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, QUARTER_YEAR, YEAR
