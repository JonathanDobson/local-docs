---
title: Google Datastore
---

# Google Datastore

Google Cloud Datastore is a highly scalable NoSQL database for your applications.

- **Engine spec module**: `superset.db_engine_specs.datastore`
- **Category**: Cloud - Google
- **Tags**: Cloud - Google, Search & NoSQL, Proprietary
- **Feature score**: 73 / 201

## Homepage url

```
https://cloud.google.com/datastore/
```

## Pypi packages

- python-datastore-sqlalchemy

## Connection string

```
datastore://{project_id}/?database={database_id}
```

## Authentication methods

- **Service Account JSON**
  - description: Upload service account credentials JSON or paste in Secure Extra
  - secure_extra:
    - **credentials_info**:
      - **type**: service_account
      - **project_id**: ...
      - **private_key_id**: ...
      - **private_key**: ...
      - **client_email**: ...
      - **client_id**: ...
      - **auth_uri**: ...
      - **token_uri**: ...

## Notes

Create a Service Account via GCP console with access to datastore datasets.

## Docs url

```
https://github.com/splasky/Python-datastore-sqlalchemy
```

## Custom errors

- **Insufficient permissions**
  - regex_name: CONNECTION_DATABASE_PERMISSIONS_REGEX
  - message_template: Unable to connect. Verify that the following roles are set on the service account: "Cloud Datastore Viewer", "Cloud Datastore User", "Cloud Datastore Creator"
  - error_type: CONNECTION_DATABASE_PERMISSIONS_ERROR
  - category: Permissions
  - issue_codes: `[1017]`
- **Table not found**
  - regex_name: TABLE_DOES_NOT_EXIST_REGEX
  - message_template: The table "%(table)s" does not exist. A valid table must be used to run this query.
  - error_type: TABLE_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1005]`
- **Column not found**
  - regex_name: COLUMN_DOES_NOT_EXIST_REGEX
  - message_template: We can't seem to resolve column "%(column)s" at line %(location)s.
  - error_type: COLUMN_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1004]`
- **Schema not found**
  - regex_name: SCHEMA_DOES_NOT_EXIST_REGEX
  - message_template: The schema "%(schema)s" does not exist. A valid schema must be used to run this query.
  - error_type: SCHEMA_DOES_NOT_EXIST_ERROR
  - category: Query
  - issue_codes: `[1003, 1016]`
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
| ssh tunneling | no |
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

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
