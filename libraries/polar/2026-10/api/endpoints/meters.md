# Polar API 2026-10 — meters

## GET /v1/meters/

operationId: `meters:list`

List Meters

List meters.

**Scopes**: `meters:read` `meters:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `query` | query | anyOf(string, null) |  | Filter by name. |
| `is_archived` | query | anyOf(boolean, null) |  | Filter on archived meters. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `MeterSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Meter_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/meters/

operationId: `meters:create`

Create Meter

Create a meter.

**Scopes**: `meters:write`

Request body (application/json): `MeterCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Meter created. | `Meter` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/meters/{id}

operationId: `meters:get`

Get Meter

Get a meter by ID.

**Scopes**: `meters:read` `meters:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The meter ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Meter` |
| 404 | Meter not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/meters/{id}

operationId: `meters:update`

Update Meter

Update a meter.

**Scopes**: `meters:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The meter ID. |

Request body (application/json): `MeterUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Meter updated. | `Meter` |
| 404 | Meter not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/meters/{id}/quantities

operationId: `meters:quantities`

Get Meter Quantities

Get quantities of a meter over a time period.

**Scopes**: `meters:read` `meters:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The meter ID. |
| `start_timestamp` | query | string (date-time) | yes | Start timestamp. |
| `end_timestamp` | query | string (date-time) | yes | End timestamp. |
| `interval` | query | `TimeInterval` | yes | Interval between two timestamps. |
| `timezone` | query | string enum: Africa/Abidjan, Africa/Accra, Africa/Addis_Ababa, Africa/Algiers, Africa/Asmara, Africa/Asmera, Africa/Bamako, Africa/Bangui, Africa/Banjul, Africa/Bissau, Africa/Blantyre, Africa/Brazzaville |  | Timezone to use for the timestamps. Default is UTC. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by external customer ID. |
| `customer_aggregation_function` | query | anyOf(`AggregationFunction`, null) |  | If set, will first compute the quantities per customer before aggregating them using the given function. If not set, the quantities will be aggregated across all events. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `MeterQuantities` |
| 404 | Meter not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
