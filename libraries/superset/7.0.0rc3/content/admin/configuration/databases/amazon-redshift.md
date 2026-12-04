---
title: Amazon Redshift
---

# Amazon Redshift

Amazon Redshift is a fully managed data warehouse service.

- **Engine spec module**: `superset.db_engine_specs.redshift`
- **Category**: Cloud - AWS
- **Tags**: Cloud - AWS, Analytical Databases, Proprietary
- **Feature score**: 44 / 201

## Homepage url

```
https://aws.amazon.com/redshift/
```

## Pypi packages

- sqlalchemy-redshift

## Connection string

```
redshift+psycopg2://{username}:{password}@{host}:5439/{database}
```

## Default port

5439

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: AWS Endpoint
- **port**: Default 5439
- **database**: Database name

## Drivers

- **psycopg2**
  - connection_string: `redshift+psycopg2://{username}:{password}@{host}:5439/{database}`
  - is_recommended: True
- **redshift_connector**
  - connection_string: `redshift+redshift_connector://{username}:{password}@{host}:5439/{database}`
  - is_recommended: False
  - notes: Supports IAM-based credentials for clusters and serverless.

## Authentication methods

- **IAM Credentials (Cluster)**
  - description: Use IAM-based temporary database credentials for Redshift clusters
  - requirements: IAM role must have redshift:GetClusterCredentials permission
  - connection_string: `redshift+redshift_connector://`
  - engine_parameters: `{"connect_args": {"iam": true, "database": "<database>", "cluster_identifier": "<cluster_identifier>", "db_user": "<db_user>"}}`
- **IAM Role (Serverless)**
  - description: Authenticate using the IAM role attached to the environment (EC2 instance profile, ECS task role, etc.). No credentials needed.
  - requirements: The attached IAM role must have redshift-serverless:GetCredentials and redshift-serverless:GetWorkgroup permissions.
  - connection_string: `redshift+redshift_connector://`
  - engine_parameters: `{"connect_args": {"iam": true, "is_serverless": true, "serverless_acct_id": "<aws account number>", "serverless_work_group": "<redshift work group>", "database": "<database>", "user": "IAMR:<superset iam role name>"}}`
- **IAM Access Key (Serverless)**
  - description: Authenticate using explicit AWS access key and secret. Suitable for local development or CI environments without an attached IAM role.
  - requirements: The IAM user must have redshift-serverless:GetCredentials and redshift-serverless:GetWorkgroup permissions.
  - connection_string: `redshift+redshift_connector://`
  - engine_parameters: `{"connect_args": {"iam": true, "is_serverless": true, "serverless_acct_id": "<aws account number>", "serverless_work_group": "<redshift work group>", "database": "<database>", "host": "<endpoint>", "port": 5439, "region": "<aws region>", "access_key_id": "<aws access key id>", "secret_access_key": "<aws secret access key>"}}`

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
  - message_template: The hostname "%(hostname)s" cannot be resolved.
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
  - invalid_fields:
    - host
- **Port closed or refused**
  - regex_name: CONNECTION_PORT_CLOSED_REGEX
  - message_template: Port %(port)s on hostname "%(hostname)s" refused the connection.
  - error_type: CONNECTION_PORT_CLOSED_ERROR
  - category: Connection
  - issue_codes: `[1008]`
  - invalid_fields:
    - host
    - port
- **Host unreachable**
  - regex_name: CONNECTION_HOST_DOWN_REGEX
  - message_template: The host "%(hostname)s" might be down, and can't be reached on port %(port)s.
  - error_type: CONNECTION_HOST_DOWN_ERROR
  - category: Connection
  - issue_codes: `[1009]`
  - invalid_fields:
    - host
    - port
- **Unknown database**
  - regex_name: CONNECTION_UNKNOWN_DATABASE_REGEX
  - message_template: We were unable to connect to your database named "%(database)s". Please verify your database name and try again.
  - error_type: CONNECTION_UNKNOWN_DATABASE_ERROR
  - category: Connection
  - issue_codes: `[1015]`
  - invalid_fields:
    - database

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
| cte in subquery | yes |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, MONTH, QUARTER, YEAR
