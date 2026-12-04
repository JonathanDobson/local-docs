# Superset 7.0.0rc3 — SQL Lab

## GET /api/v1/sqllab/


Get the bootstrap data for SqlLab page

Assembles SQLLab bootstrap data (active_tab, databases, queries, tab_state_ids) in a single endpoint. The data can be assembled from the current user's id.

| Response | Description | Body |
|---|---|---|
| 200 | Returns the initial bootstrap data for SqlLab | `SQLLabBootstrapSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/sqllab/estimate/


Estimate the SQL query execution cost

Request body (application/json): `EstimateQueryCostSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Query estimation result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/sqllab/execute/


Execute a SQL query

Request body (application/json): `ExecutePayloadSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Query execution result | `QueryExecutionResponseSchema` |
| 202 | Query execution result, query still running | `QueryExecutionResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/sqllab/export/{client_id}/


Export the SQL query results to a CSV

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_id` | path | integer | yes | The SQL query result identifier |

| Response | Description | Body |
|---|---|---|
| 200 | SQL query results | string |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/sqllab/export_streaming/


Export SQL query results to CSV with streaming

Request body (application/x-www-form-urlencoded): object

| Response | Description | Body |
|---|---|---|
| 200 | Streaming CSV export | string |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/sqllab/format_sql/


Format SQL code

Request body (application/json): `FormatQueryPayloadSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Format SQL result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/sqllab/results/


Get the result of a SQL query execution

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | SQL query execution result | `QueryExecutionResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 410 | Gone (`410`) | object |
| 500 | Fatal error (`500`) | object |
