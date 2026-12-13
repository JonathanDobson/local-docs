---
title: Apache Druid
---

# Apache Druid

Apache Druid is a high performance real-time analytics database.

- **Engine spec module**: `superset.db_engine_specs.druid`
- **Category**: Apache Projects
- **Tags**: Apache Projects, Time Series Databases, Open Source
- **Feature score**: 47 / 201

## Homepage url

```
https://druid.apache.org/
```

## Pypi packages

- pydruid

## Connection string

```
druid://{username}:{password}@{host}:{port}/druid/v2/sql
```

## Default port

9088

## Parameters

- **username**: Database username
- **password**: Database password
- **host**: IP address or URL of the host
- **port**: Default 9088

## Ssl configuration

- **custom_certificate**: Add certificate in Root Certificate field. pydruid will automatically use https.
- **disable_ssl_verification**:
  - **engine_params**:
    - **connect_args**: `{"scheme": "https", "ssl_verify_cert": false}`

## Advanced features

- **aggregations**: Define common aggregations in datasource edit view under List Druid Column tab.
- **post_aggregations**: Create metrics with postagg as Metric Type and provide valid JSON post-aggregation definition.

## Notes

A native Druid connector ships with Superset (behind DRUID_IS_ACTIVE flag) but SQLAlchemy connector via pydruid is preferred.

## Compatible databases

- **Imply**
  - description: Imply is a fully-managed cloud platform and enterprise distribution built on Apache Druid. It provides real-time analytics with enterprise security and support.
  - homepage_url: `https://imply.io/`
  - categories: `["Time Series Databases", "Cloud Data Warehouses", "Hosted Open Source"]`
  - pypi_packages: `["pydruid"]`
  - connection_string: `druid://{username}:{password}@{host}/druid/v2/sql`
  - docs_url: `https://docs.imply.io/`

## Supported features

| Feature | Supported |
|---|---|
| joins | no |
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

**Time grains**: SECOND, FIVE_SECONDS, THIRTY_SECONDS, MINUTE, FIVE_MINUTES, TEN_MINUTES, FIFTEEN_MINUTES, THIRTY_MINUTES, HOUR, SIX_HOURS, DAY, WEEK, WEEK_STARTING_SUNDAY, WEEK_ENDING_SATURDAY, MONTH, QUARTER, YEAR
