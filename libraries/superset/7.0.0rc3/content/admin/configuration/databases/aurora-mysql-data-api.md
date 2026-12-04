---
title: Aurora MySQL (Data API)
---

# Aurora MySQL (Data API)

MySQL is a popular open-source relational database.

- **Engine spec module**: `superset.db_engine_specs.aurora`
- **Category**: Traditional RDBMS
- **Tags**: Traditional RDBMS, Open Source
- **Feature score**: 59 / 201

## Homepage url

```
https://www.mysql.com/
```

## Pypi packages

- mysqlclient

## Connection string

```
mysql://{username}:{password}@{host}/{database}
```

## Default port

3306

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: localhost, 127.0.0.1, IP address, or hostname
- **database**: Database name

## Host examples

- **Localhost**
  - host: localhost or 127.0.0.1
- **Docker on Linux**
  - host: 172.18.0.1
- **Docker on macOS**
  - host: docker.for.mac.host.internal
- **On-premise**
  - host: IP address or hostname

## Drivers

- **mysqlclient**
  - connection_string: `mysql://{username}:{password}@{host}/{database}`
  - is_recommended: True
  - notes: Recommended driver. May fail with caching_sha2_password auth.
- **mysql-connector-python**
  - connection_string: `mysql+mysqlconnector://{username}:{password}@{host}/{database}`
  - is_recommended: False
  - notes: Required for newer MySQL databases using caching_sha2_password authentication.

## Compatible databases

- **MariaDB**
  - description: MariaDB is a community-developed fork of MySQL, fully compatible with MySQL.
  - homepage_url: `https://mariadb.org/`
  - pypi_packages: `["mysqlclient"]`
  - connection_string: `mysql://{username}:{password}@{host}:{port}/{database}`
  - categories: `["Open Source"]`
- **Amazon Aurora MySQL**
  - description: Amazon Aurora MySQL is a fully managed, MySQL-compatible relational database with up to 5x the throughput of standard MySQL.
  - homepage_url: `https://aws.amazon.com/rds/aurora/`
  - pypi_packages: `["sqlalchemy-aurora-data-api"]`
  - connection_string: `mysql+auroradataapi://{aws_access_id}:{aws_secret_access_key}@/{database_name}?aurora_cluster_arn={aurora_cluster_arn}&secret_arn={secret_arn}&region_name={region_name}`
  - parameters:
    - **aws_access_id**: AWS Access Key ID
    - **aws_secret_access_key**: AWS Secret Access Key
    - **database_name**: Database name
    - **aurora_cluster_arn**: Aurora cluster ARN
    - **secret_arn**: Secrets Manager ARN for credentials
    - **region_name**: AWS region (e.g., us-east-1)
  - notes: Uses the Data API for serverless access. Standard MySQL connections also work with mysqlclient.
  - categories: `["Cloud - AWS", "Hosted Open Source"]`

## Supported features

| Feature | Supported |
|---|---|
| joins | yes |
| subqueries | yes |
| dynamic schema | yes |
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
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
