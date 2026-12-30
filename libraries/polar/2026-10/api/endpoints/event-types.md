# Polar API 2026-10 — event-types

## GET /v1/event-types/

operationId: `event-types:list`

List Event Types

List event types with aggregated statistics.

**Scopes**: `events:read` `events:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by external customer ID. |
| `query` | query | anyOf(string, null) |  | Query to filter event types by name or label. |
| `root_events` | query | boolean |  | When true, only return event types with root events (parent_id IS NULL). |
| `parent_id` | query | anyOf(string (uuid), null) |  | Filter by specific parent event ID. |
| `source` | query | anyOf(`EventSource`, null) |  | Filter by event source (system or user). |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `EventTypesSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_EventTypeWithStats_` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/event-types/{id}

operationId: `event-types:update`

Update Event Type

Update an event type's label.

**Scopes**: `events:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The event type ID. |

Request body (application/json): `EventTypeUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `EventType` |
| 404 | Not Found |  |
| 422 | Validation Error | `HTTPValidationError` |
