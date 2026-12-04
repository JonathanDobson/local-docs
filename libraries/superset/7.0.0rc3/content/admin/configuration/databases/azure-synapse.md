---
title: Azure Synapse
---

# Azure Synapse

Azure Synapse Analytics is a cloud-based enterprise data warehouse from Microsoft that combines big data and data warehousing.

- **Engine spec module**: `superset.db_engine_specs.mssql`
- **Category**: Cloud - Azure
- **Tags**: Cloud Data Warehouses, Analytical Databases, Proprietary
- **Feature score**: 44 / 201

## Homepage url

```
https://azure.microsoft.com/en-us/products/synapse-analytics/
```

## Pypi packages

- pymssql

## Connection string

```
mssql+pymssql://{username}@{server}:{password}@{server}.database.windows.net:1433/{database}
```

## Custom errors

- **Access denied**
  - regex_name: CONNECTION_ACCESS_DENIED_REGEX
  - message_template: Either the username "%(username)s", password, or database name "%(database)s" is incorrect.
  - error_type: CONNECTION_ACCESS_DENIED_ERROR
  - category: Authentication
  - issue_codes: `[1014, 1015]`
- **Invalid hostname**
  - regex_name: CONNECTION_INVALID_HOSTNAME_REGEX
  - message_template: The hostname "%(hostname)s" cannot be resolved.
  - error_type: CONNECTION_INVALID_HOSTNAME_ERROR
  - category: Connection
  - issue_codes: `[1007]`
- **Port closed or refused**
  - regex_name: CONNECTION_PORT_CLOSED_REGEX
  - message_template: Port %(port)s on hostname "%(hostname)s" refused the connection.
  - error_type: CONNECTION_PORT_CLOSED_ERROR
  - category: Connection
  - issue_codes: `[1008]`
- **Host unreachable**
  - regex_name: CONNECTION_HOST_DOWN_REGEX
  - message_template: The host "%(hostname)s" might be down, and can't be reached on port %(port)s.
  - error_type: CONNECTION_HOST_DOWN_ERROR
  - category: Connection
  - issue_codes: `[1009]`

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
| cte in subquery | no |
| sql comments | yes |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
