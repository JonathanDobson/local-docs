# Polar API 2026-10 — payments

## GET /v1/payments/

operationId: `payments:list`

List Payments

List payments.

**Scopes**: `payments:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `checkout_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by checkout ID. |
| `order_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by order ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `status` | query | anyOf(`PaymentStatus`, array of `PaymentStatus`, null) |  | Filter by payment status. |
| `method` | query | anyOf(string, array of string, null) |  | Filter by payment method. |
| `customer_email` | query | anyOf(string, array of string, null) |  | Filter by customer email. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `PaymentSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Payment_` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/payments/{id}

operationId: `payments:get`

Get Payment

Get a payment by ID.

**Scopes**: `payments:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The payment ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Payment` |
| 404 | Payment not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
