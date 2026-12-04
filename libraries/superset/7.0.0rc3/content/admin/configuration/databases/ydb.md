---
title: YDB
---

# YDB

YDB is a distributed SQL database by Yandex.

- **Engine spec module**: `superset.db_engine_specs.ydb`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 23 / 201

## Homepage url

```
https://ydb.tech/
```

## Pypi packages

- ydb-sqlalchemy

## Connection string

```
ydb://{host}:{port}/{database_name}
```

## Default port

2135

## Engine parameters

- **Protocol**
  - description: Specify connection protocol (default: grpc)
  - secure_extra:
    - **protocol**: grpcs

## Authentication methods

- **Static Credentials**
  - description: Username/password authentication
  - secure_extra:
    - **credentials**:
      - **username**: ...
      - **password**: ...
- **Access Token**
  - description: Token-based authentication
  - secure_extra:
    - **credentials**:
      - **token**: ...
- **Service Account**
  - description: Service account JSON credentials
  - secure_extra:
    - **credentials**:
      - **service_account_json**:
        - **id**: ...
        - **service_account_id**: ...
        - **private_key**: ...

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
| file upload | no |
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

**Time grains**: SECOND, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
