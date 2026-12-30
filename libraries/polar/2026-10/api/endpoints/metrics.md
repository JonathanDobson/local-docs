# Polar API 2026-10 — metrics

## GET /v1/metrics/

operationId: `metrics:get`

Get Metrics

Get metrics about your orders and subscriptions.

Currency values are output in cents.

**Scopes**: `metrics:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `start_date` | query | string (date) | yes | Start date. |
| `end_date` | query | string (date) | yes | End date. |
| `timezone` | query | string enum: Africa/Abidjan, Africa/Accra, Africa/Addis_Ababa, Africa/Algiers, Africa/Asmara, Africa/Asmera, Africa/Bamako, Africa/Bangui, Africa/Banjul, Africa/Bissau, Africa/Blantyre, Africa/Brazzaville |  | Timezone to use for the timestamps. Default is UTC. |
| `interval` | query | `TimeInterval` | yes | Interval between two timestamps. |
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `billing_type` | query | anyOf(`ProductBillingType`, array of `ProductBillingType`, null) |  | Filter by billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `metrics` | query | anyOf(array of string, null) |  | List of metric slugs to focus on. When provided, only the queries needed for these metrics will be executed, improving performance. If not provided, all metrics are returned. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `MetricsResponse` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/metrics/limits

operationId: `metrics:limits`

Get Metrics Limits

Get the interval limits for the metrics endpoint.

**Scopes**: `metrics:read`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `MetricsLimits` |
