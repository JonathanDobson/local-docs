# Twilio - Insights 1.1.0 — TwilioInsights

## GET /v3/InsightsDomains/Conversations/Query

operationId: `FetchQueryResults`

Retrieve paginated query results

Retrieve subsequent pages of a synchronous query using a page token.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageToken` | query | string | yes | Pagination token |

| Response | Description | Body |
|---|---|---|
| 200 | Successful query response | `InsightsQueryResponse` |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## POST /v3/InsightsDomains/Conversations/Query

operationId: `CreateQueryResults`

Execute a synchronous semantic query

Execute a semantic query against the Conversations domain.
Returns results inline. For long-running queries, use the QueryJobs endpoint.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) |  | Number of items per page |

Request body (application/json): `InsightsQueryRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Successful query response | `InsightsQueryResponse` |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/InsightsDomains/Conversations/Metadata

operationId: `FetchMetadata`

Retrieve domain metadata

Returns available cubes, measures, and dimensions for the Conversations domain.

| Response | Description | Body |
|---|---|---|
| 200 | successful operation | `InsightsMetadataResponse` |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
