# Twilio - Webhooks Configuration 1.0.0 — Operations

## GET /v1/Webhooks/Operations

operationId: `ListOperation`

List all Operations

Returns a paginated list of async Rule operations.

Use this endpoint to recover a lost `Operation-Id` — for example, after a process crash
before the ID was persisted. Results are sorted by `createdAt` descending (newest first).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |
| `status` | query | string enum: PENDING, RUNNING, COMPLETED, CANCELLED, FAILED |  | Filter by operation state |
| `resourceId` | query | string |  | Filter operations affecting a specific resource ID |

| Response | Description | Body |
|---|---|---|
| 200 | List of Operations | `OperationsList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v1/Webhooks/Operations/{operationId}

operationId: `FetchOperation`

Get Operation status

Check status of an async Rule operation.

### Operation Lifecycle

Operations transition from `PENDING` to `COMPLETED` status within 30-60 seconds of a Rule mutation being accepted (202 Accepted with `Operation-Id` header).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operationId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Operation status | `Operation` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | Operation not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
