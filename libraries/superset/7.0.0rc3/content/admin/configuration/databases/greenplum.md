---
title: Greenplum
---

# Greenplum

VMware Greenplum is a massively parallel processing (MPP) database built on PostgreSQL.

- **Engine spec module**: `superset.db_engine_specs.greenplum`
- **Category**: Other Databases
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 94 / 201

## Homepage url

```
https://greenplum.org/
```

## Pypi packages

- sqlalchemy-greenplum
- psycopg2

## Connection string

```
greenplum://{username}:{password}@{host}:{port}/{database}
```

## Default port

5432

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: Greenplum coordinator host
- **port**: Default 5432
- **database**: Database name

## Docs url

```
https://docs.vmware.com/en/VMware-Greenplum/
```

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
| query cost estimation | yes |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
