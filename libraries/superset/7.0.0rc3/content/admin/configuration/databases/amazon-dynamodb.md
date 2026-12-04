---
title: Amazon DynamoDB
---

# Amazon DynamoDB

Amazon DynamoDB is a serverless NoSQL database with SQL via PartiQL.

- **Engine spec module**: `superset.db_engine_specs.dynamodb`
- **Category**: Cloud - AWS
- **Tags**: Cloud - AWS, Search & NoSQL, Proprietary
- **Feature score**: 32 / 201

## Homepage url

```
https://aws.amazon.com/dynamodb/
```

## Pypi packages

- pydynamodb

## Connection string

```
dynamodb://{aws_access_key_id}:{aws_secret_access_key}@dynamodb.{region}.amazonaws.com:443?connector=superset
```

## Parameters

- **aws_access_key_id**: AWS access key ID
- **aws_secret_access_key**: AWS secret access key
- **region**: AWS region (e.g., us-east-1)

## Notes

Uses PartiQL for SQL queries. Requires connector=superset parameter.

## Docs url

```
https://github.com/passren/PyDynamoDB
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
