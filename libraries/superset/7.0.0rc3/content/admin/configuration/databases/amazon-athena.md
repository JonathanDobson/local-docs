---
title: Amazon Athena
---

# Amazon Athena

Amazon Athena is an interactive query service for analyzing data in S3 using SQL.

- **Engine spec module**: `superset.db_engine_specs.athena`
- **Category**: Cloud - AWS
- **Tags**: Cloud - AWS, Query Engines, Proprietary
- **Feature score**: 30 / 201

## Homepage url

```
https://aws.amazon.com/athena/
```

## Pypi packages

- pyathena[pandas]

## Connection string

```
awsathena+rest://{aws_access_key_id}:{aws_secret_access_key}@athena.{region_name}.amazonaws.com/{schema_name}?s3_staging_dir={s3_staging_dir}
```

## Drivers

- **PyAthena (REST)**
  - pypi_package: pyathena[pandas]
  - connection_string: `awsathena+rest://{aws_access_key_id}:{aws_secret_access_key}@athena.{region_name}.amazonaws.com/{schema_name}?s3_staging_dir={s3_staging_dir}`
  - is_recommended: True
  - notes: `No Java required. URL-encode special characters (e.g., s3:// -> s3%3A//).`
- **PyAthenaJDBC**
  - connection_string: `awsathena+jdbc://{aws_access_key_id}:{aws_secret_access_key}@athena.{region_name}.amazonaws.com/{schema_name}?s3_staging_dir={s3_staging_dir}`
  - is_recommended: False
  - notes: Requires Amazon Athena JDBC driver.

## Engine parameters

- **IAM Role Assumption**
  - description: Assume a specific IAM role for queries
  - json: `{"connect_args": {"role_arn": "<role arn>"}}`

## Notes

```
URL-encode special characters in s3_staging_dir (e.g., s3:// becomes s3%3A//).
```

## Custom errors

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
| catalog | no |
| dynamic catalog | no |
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

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
