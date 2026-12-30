# Polar API 2026-10 — events

## GET /v1/events/

operationId: `events:list`

List Events

List events.

**Scopes**: `events:read` `events:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `query` | query | anyOf(string, null) |  | Query to filter events. |
| `filter` | query | anyOf(string, null) |  | Filter events following filter clauses. JSON string following the same schema a meter filter clause. |
| `start_timestamp` | query | anyOf(string (date-time), null) |  | Filter events after this timestamp. |
| `end_timestamp` | query | anyOf(string (date-time), null) |  | Filter events before this timestamp. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by external customer ID. |
| `meter_id` | query | anyOf(string (uuid4), null) |  | Filter by a meter filter clause. |
| `name` | query | anyOf(string, array of string, null) |  | Filter by event name. |
| `source` | query | anyOf(`EventSource`, array of `EventSource`, null) |  | Filter by event source. |
| `parent_id` | query | anyOf(string (uuid4), null) |  | When combined with depth, use this event as the anchor instead of root events. |
| `depth` | query | anyOf(integer, null) |  | Fetch descendants up to this depth. When set: 0=root events only, 1=roots+children, etc. Max 5. When not set, returns all events. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `EventSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | anyOf(`ListResource_Event_`, `ListResourceWithCursorPagination_Event_`) |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/events/names

operationId: `events:list_names`

List Event Names

List event names.

**Scopes**: `events:read` `events:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by external customer ID. |
| `source` | query | anyOf(`EventSource`, array of `EventSource`, null) |  | Filter by event source. |
| `query` | query | anyOf(string, null) |  | Query to filter event names. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `EventNamesSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_EventName_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/events/{id}

operationId: `events:get`

Get Event

Get an event by ID.

**Scopes**: `events:read` `events:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The event ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Event` |
| 404 | Event not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/events/ingest

operationId: `events:ingest`

Ingest Events

Ingest batch of events.

**Scopes**: `events:write`

Request body (application/json): `EventsIngest`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `EventsIngestResponse` |
| 422 | Validation Error | `HTTPValidationError` |
