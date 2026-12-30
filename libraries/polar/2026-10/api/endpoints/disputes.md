# Polar API 2026-10 — disputes

## GET /v1/disputes/

operationId: `disputes:list`

List Disputes

List disputes.

**Scopes**: `disputes:read` `disputes:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `order_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by order ID. |
| `status` | query | anyOf(`DisputeStatus`, array of `DisputeStatus`, null) |  | Filter by dispute status. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `DisputeSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Dispute_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/disputes/{id}

operationId: `disputes:get`

Get Dispute

Get a dispute by ID.

**Scopes**: `disputes:read` `disputes:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The dispute ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Dispute` |
| 404 | Dispute not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/disputes/{id}/accept

operationId: `disputes:accept`

Accept Dispute

Accept a dispute, conceding the chargeback.

Closes the dispute with the processor (settling it as `lost`) and records
the merchant's decision on the dispute's support case.

**Scopes**: `disputes:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The dispute ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Dispute` |
| 404 | Dispute not found. | `ResourceNotFound` |
| 409 | Conflict | `DisputeNotOpenError` |
| 422 | Validation Error | `HTTPValidationError` |
