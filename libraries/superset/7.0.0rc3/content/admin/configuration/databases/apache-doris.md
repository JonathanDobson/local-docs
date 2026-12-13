---
title: Apache Doris
---

# Apache Doris

Apache Doris is a high-performance real-time analytical database.

- **Engine spec module**: `superset.db_engine_specs.doris`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Analytical Databases, Open Source
- **Feature score**: 79 / 201

## Homepage url

```
https://doris.apache.org/
```

## Pypi packages

- pydoris

## Connection string

```
doris://{username}:{password}@{host}:{port}/{catalog}.{database}
```

## Default port

9030

## Parameters

- **username**: User name
- **password**: Password
- **host**: Doris FE Host
- **port**: Doris FE port
- **catalog**: Catalog name
- **database**: Database name

## Custom errors

- **Access denied**
  - regex_name: CONNECTION_ACCESS_DENIED_REGEX
  - message_template: Either the username "%(username)s" or the password is incorrect.
  - error_type: CONNECTION_ACCESS_DENIED_ERROR
  - category: Authentication
  - issue_codes: `[1014, 1015]`
  - invalid_fields:
    - username
    - password
- **Invalid hostname**
  - regex_name: CONNECTION_INVALID_HOSTNAME_REGEX
  - message_template: Unknown Doris server host "%(hostname)s".
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
  - invalid_fields:
    - host
- **Host unreachable**
  - regex_name: CONNECTION_HOST_DOWN_REGEX
  - message_template: The host "%(hostname)s" might be down and can't be reached.
  - error_type: CONNECTION_HOST_DOWN_ERROR
  - category: Connection
  - issue_codes: `[1009]`
  - invalid_fields:
    - host
    - port
- **Unknown database**
  - regex_name: CONNECTION_UNKNOWN_DATABASE_REGEX
  - message_template: Unable to connect to database "%(database)s".
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`
  - invalid_fields:
    - database
- **SQL syntax error**
  - regex_name: SYNTAX_ERROR_REGEX
  - message_template: Please check your query for syntax errors near "%(server_error)s". Then, try running your query again.
  - error_type: SYNTAX_ERROR
  - category: Query
  - issue_codes: `[1030]`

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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
