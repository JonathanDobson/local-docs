# Polar API 2026-10 — refunds

## GET /v1/refunds/

operationId: `refunds:list`

List Refunds

List refunds.

**Scopes**: `refunds:read` `refunds:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by refund ID. |
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `order_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by order ID. |
| `subscription_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by subscription ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by customer external ID. |
| `succeeded` | query | anyOf(boolean, null) |  | Filter by `succeeded`. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `RefundSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Refund_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/refunds/

operationId: `refunds:create`

Create Refund

Create a refund.

**Scopes**: `refunds:write`

Request body (application/json): `RefundCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Refund created. | `Refund` |
| 403 | Order is already fully refunded. | `RefundedAlready` |
| 409 | Stripe already refunded the payment at its own expense. | `RefundPaymentAlreadyRefundedByStripe` |
| 422 | Validation Error | `HTTPValidationError` |
