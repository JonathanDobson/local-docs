# Conversation Orchestrator 2.0.0 — ConversationsV2Operation

## GET /v2/ControlPlane/Operations/{id}

operationId: `FetchOperationStatus`

Get Operation Status

Retrieve the current status of a long-running operation.
Operations progress through: PENDING -> RUNNING -> COMPLETED or FAILED.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Operation status | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
