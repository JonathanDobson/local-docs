# Twilio - Insights 1.1.0 — TwilioInsightsAsync

## GET /v3/InsightsDomains/Conversations/QueryJobs

operationId: `ListQueryJobs`

Retrieve a list of asynchronous queries

Returns a paginated list of asynchronous query operations for the authenticated account.
Optionally filter by status.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |
| `status` | query | `LongRunningOperationStatus` |  | The operation status to filter results by. |

| Response | Description | Body |
|---|---|---|
| 200 | Paginated list of async query operations | `QueryJobListResponse` |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## POST /v3/InsightsDomains/Conversations/QueryJobs

operationId: `CreateQueryJob`

Submit an asynchronous query

Submit a long-running semantic query against the Conversations domain.
Returns 202 Accepted with an operationId and a Location header pointing
to the QueryJobs status endpoint for polling.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string (uuid) |  | A client-generated UUIDv7 key that ensures idempotent behavior. Submitting the same key with an identical request returns the same operation without re-execution. Scoped to Account + Region. Retained for 24 hours. |

Request body (application/json): `InsightsQueryRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Async query accepted | `QueryJobSubmitResponse` |
| 400 | Bad request | object |
| 422 | Unprocessable content (idempotency key payload mismatch) | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/InsightsDomains/Conversations/QueryJobs/{operationId}

operationId: `FetchQueryJobStatus`

Retrieve asynchronous query status and results

Poll the operation status. When status is COMPLETED, the response
includes query results inline.
When FAILED, the response includes error details conforming to the
OperationError schema.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operationId` | path | string (Proc_JobTtid) | yes | The unique identifier for the asynchronous query operation, in TTID format. |

| Response | Description | Body |
|---|---|---|
| 200 | Operation status (may include results if COMPLETED) | `QueryJobStatusResponse` |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## DELETE /v3/InsightsDomains/Conversations/QueryJobs/{operationId}

operationId: `DeleteQueryJob`

Cancel an asynchronous query

Request cancellation of a PENDING or RUNNING asynchronous query operation.
Returns 200 OK with the operation's current status. The client
should poll the status endpoint to confirm the terminal CANCELLED state.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operationId` | path | string (Proc_JobTtid) | yes | The unique identifier for the asynchronous query operation, in TTID format. |

| Response | Description | Body |
|---|---|---|
| 200 | Cancellation request processed — returns the operation's current status | `QueryJobStatusResponse` |
| 409 | Operation already in a terminal state (CANCELLED, COMPLETED, or FAILED) | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/InsightsDomains/Conversations/QueryJobs/{operationId}/Results

operationId: `FetchQueryJobResults`

Retrieve asynchronous query results

Retrieve paginated results for a completed asynchronous query operation.
The resultUrl in the status response points to this endpoint.
Returns 404 if the operation is not yet COMPLETED or has expired.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operationId` | path | string (Proc_JobTtid) | yes | The unique identifier for the asynchronous query operation, in TTID format. |
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | Query results | `InsightsQueryResponse` |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
