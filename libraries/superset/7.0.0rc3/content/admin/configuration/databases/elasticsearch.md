---
title: Elasticsearch
---

# Elasticsearch

Elasticsearch is a distributed search and analytics engine. Query data using Elasticsearch SQL or OpenSearch SQL syntax.

- **Engine spec module**: `superset.db_engine_specs.elasticsearch`
- **Category**: Search & NoSQL
- **Tags**: Search & NoSQL, Open Source
- **Feature score**: 37 / 201

## Homepage url

```
https://www.elastic.co/elasticsearch/
```

## Pypi packages

- elasticsearch-dbapi

## Connection string

```
elasticsearch+https://{user}:{password}@{host}:9243/
```

## Default port

9243

## Parameters

- **user**: Elasticsearch username
- **password**: Elasticsearch password
- **host**: Elasticsearch host

## Drivers

- **Elasticsearch SQL API (Recommended)**
  - pypi_package: elasticsearch-dbapi
  - connection_string: `elasticsearch+https://{user}:{password}@{host}:9243/`
  - is_recommended: True
  - notes: For Elastic Cloud and self-hosted Elasticsearch with SQL enabled.
- **OpenDistro / OpenSearch SQL**
  - pypi_package: elasticsearch-dbapi
  - connection_string: `odelasticsearch+https://{user}:{password}@{host}:9200/`
  - is_recommended: False
  - notes: For OpenDistro Elasticsearch or Amazon OpenSearch Service.

## Compatible databases

- **Elastic Cloud**
  - description: Elastic Cloud is the official managed Elasticsearch service from Elastic. It includes Elasticsearch, Kibana, and enterprise features with automatic scaling.
  - homepage_url: `https://www.elastic.co/cloud/`
  - categories: `["Search & NoSQL", "Hosted Open Source"]`
  - pypi_packages: `["elasticsearch-dbapi"]`
  - connection_string: `elasticsearch+https://{user}:{password}@{deployment}.{region}.cloud.es.io:9243/`
  - docs_url: `https://www.elastic.co/guide/en/cloud/current/`
- **Amazon OpenSearch Service**
  - description: Amazon OpenSearch Service (successor to Amazon Elasticsearch Service) is a managed search and analytics service on AWS.
  - homepage_url: `https://aws.amazon.com/opensearch-service/`
  - categories: `["Search & NoSQL", "Cloud - AWS", "Hosted Open Source"]`
  - pypi_packages: `["elasticsearch-dbapi"]`
  - connection_string: `odelasticsearch+https://{user}:{password}@{host}:443/`
  - docs_url: `https://docs.aws.amazon.com/opensearch-service/latest/developerguide/`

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
| sql comments | no |
| alias in select | yes |
| alias in orderby | yes |
| order by not in select | yes |
| masked encrypted extra | no |
| custom errors | no |

**Time grains**: SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, YEAR
