---
title: Azure Data Explorer
---

# Azure Data Explorer

Azure Data Explorer (Kusto) is a fast, fully managed data analytics service from Microsoft Azure. Query data using SQL or native KQL syntax.

- **Engine spec module**: `superset.db_engine_specs.kusto`
- **Category**: Cloud - Azure
- **Tags**: Cloud - Azure, Analytical Databases, Proprietary
- **Feature score**: 54 / 201

## Homepage url

```
https://azure.microsoft.com/en-us/products/data-explorer/
```

## Pypi packages

- sqlalchemy-kusto

## Connection string

```
kustosql+https://{cluster}.kusto.windows.net/{database}?msi=False&azure_ad_client_id={client_id}&azure_ad_client_secret={client_secret}&azure_ad_tenant_id={tenant_id}
```

## Parameters

- **cluster**: Azure Data Explorer cluster name
- **database**: Database name
- **client_id**: Azure AD application (client) ID
- **client_secret**: Azure AD application secret
- **tenant_id**: Azure AD tenant ID

## Drivers

- **SQL Interface (Recommended)**
  - pypi_package: sqlalchemy-kusto
  - connection_string: `kustosql+https://{cluster}.kusto.windows.net/{database}?msi=False&azure_ad_client_id={client_id}&azure_ad_client_secret={client_secret}&azure_ad_tenant_id={tenant_id}`
  - is_recommended: True
  - notes: Use familiar SQL syntax to query Azure Data Explorer.
- **KQL (Kusto Query Language)**
  - pypi_package: sqlalchemy-kusto
  - connection_string: `kustokql+https://{cluster}.kusto.windows.net/{database}?msi=False&azure_ad_client_id={client_id}&azure_ad_client_secret={client_secret}&azure_ad_tenant_id={tenant_id}`
  - is_recommended: False
  - notes: Use native Kusto Query Language for advanced analytics.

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
| sql comments | no |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, HALF_HOUR, HOUR, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_STARTING_MONDAY, MONTH, QUARTER, YEAR
