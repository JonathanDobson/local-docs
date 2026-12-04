# Superset 7.0.0rc3 — Datasources

## GET /api/v1/datasource/


List datasets and semantic views combined

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Combined list of datasets and semantic views |  |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/datasource/{datasource_type}/{datasource_id}


Get datasource metadata and capabilities

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datasource_type` | path | string | yes |  |
| `datasource_id` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Datasource metadata plus a capabilities block | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/datasource/{datasource_type}/{datasource_id}/column/{column_name}/values/


Get possible values for a datasource column

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datasource_type` | path | string | yes | The type of datasource |
| `datasource_id` | path | integer | yes | The id of the datasource |
| `column_name` | path | string | yes | The name of the column to get values for |
| `q` | query | string |  | Optional case-insensitive substring; only values containing it are returned. Lets the client search the full column rather than the truncated first page. |

| Response | Description | Body |
|---|---|---|
| 200 | A List of distinct values for the column | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/compatible


Get compatible metrics and dimensions

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datasource_type` | path | string | yes |  |
| `datasource_id` | path | integer | yes |  |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | Compatible metrics and dimensions | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/query


Query a datasource by its semantic definitions

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datasource_type` | path | string | yes |  |
| `datasource_id` | path | integer | yes |  |

Request body (application/json): `DatasourceQuerySchema`

| Response | Description | Body |
|---|---|---|
| 200 | Query result | object, string (binary) |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/validate_expression/


Validate a SQL expression against a datasource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `datasource_type` | path | string | yes | The type of datasource |
| `datasource_id` | path | integer | yes | The id of the datasource |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | Validation result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
