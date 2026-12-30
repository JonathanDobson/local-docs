# Polar API 2026-10 — customer_meters

## GET /v1/customer-meters/

operationId: `customer_meters:list`

List Customer Meters

List customer meters.

**Scopes**: `customer_meters:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by external customer ID. |
| `meter_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by meter ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomerMeterSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomerMeter_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/customer-meters/{id}

operationId: `customer_meters:get`

Get Customer Meter

Get a customer meter by ID.

**Scopes**: `customer_meters:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The customer meter ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomerMeter` |
| 404 | Customer meter not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
