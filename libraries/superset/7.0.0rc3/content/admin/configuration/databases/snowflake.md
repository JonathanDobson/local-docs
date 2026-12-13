---
title: Snowflake
---

# Snowflake

Snowflake is a cloud-native data warehouse.

- **Engine spec module**: `superset.db_engine_specs.snowflake`
- **Category**: Cloud Data Warehouses
- **Tags**: Cloud Data Warehouses, Analytical Databases, Proprietary
- **Feature score**: 72 / 201

## Homepage url

```
https://www.snowflake.com/
```

## Pypi packages

- snowflake-sqlalchemy

## Connection string

```
snowflake://{user}:{password}@{account}.{region}/{database}?role={role}&warehouse={warehouse}
```

## Install instructions

```
echo "snowflake-sqlalchemy" >> ./docker/requirements-local.txt
```

## Connection examples

- **With role and warehouse**
  - connection_string: `snowflake://{user}:{password}@{account}.{region}/{database}?role={role}&warehouse={warehouse}`
- **With defaults (role/warehouse optional)**
  - connection_string: `snowflake://{user}:{password}@{account}.{region}/{database}`

## Authentication methods

- **Key Pair Authentication**
  - description: Use RSA key pair instead of password
  - requirements: Key pair must be generated and public key registered in Snowflake
  - notes: Merge multi-line private key to one line with \n between lines.

## Notes

Schema is not required in connection string. Ensure user has privileges for all databases/schemas/tables/views/warehouses.

## Docs url

```
https://docs.snowflake.com/en/user-guide/key-pair-auth.html
```

## Custom errors

- **Object not found**
  - regex_name: OBJECT_DOES_NOT_EXIST_REGEX
  - message_template: %(object)s does not exist in this database.
  - error_type: OBJECT_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1029]`
- **SQL syntax error**
  - regex_name: SYNTAX_ERROR_REGEX
  - message_template: Please check your query for syntax errors at or near "%(syntax_error)s". Then, try running your query again.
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

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
