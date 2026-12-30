# Polar API 2026-10 — orders

## GET /v1/orders/

operationId: `orders:list`

List Orders

List orders.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `product_billing_type` | query | anyOf(`ProductBillingType`, array of `ProductBillingType`, null) |  | Filter by product billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases. |
| `discount_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by discount ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by customer external ID. |
| `checkout_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by checkout ID. |
| `subscription_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by subscription ID. |
| `status` | query | anyOf(`OrderStatus`, array of `OrderStatus`, null) |  | Filter by order status. |
| `created_after` | query | anyOf(string (date-time), null) |  | Only include orders created after this date |
| `created_before` | query | anyOf(string (date-time), null) |  | Only include orders created before this date |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `OrderSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Order_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/orders/

operationId: `orders:create`

Create Order

Create a draft order for an off-session charge against a saved payment
method. The order is created with `status=draft` and no invoice number;
call `POST /v1/orders/{id}/finalize` to attempt the charge.

The organization must have the `off_session_charges_enabled` feature flag.

**Scopes**: `orders:write`

Request body (application/json): `OrderCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Successful Response | `Order` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/orders/export

operationId: `orders:export`

Export Orders

Export orders as a CSV file.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `status` | query | anyOf(`OrderStatus`, array of `OrderStatus`, null) |  | Filter by order status. |
| `created_after` | query | anyOf(string (date-time), null) |  | Only include orders created after this date. Must include a UTC offset. |
| `created_before` | query | anyOf(string (date-time), null) |  | Only include orders created before this date. Must include a UTC offset. |
| `timezone` | query | string |  | Time zone used to render dates in the CSV. |
| `columns` | query | anyOf(`OrderExportColumn`, array of `OrderExportColumn`, null) |  | Columns to include in the CSV, in order. Defaults to email, created_at, product, net_amount, currency, status and invoice_number. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | string |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/orders/{id}

operationId: `orders:get`

Get Order

Get an order by ID.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Order` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/orders/{id}

operationId: `orders:update`

Update Order

Update an order.

**Scopes**: `orders:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

Request body (application/json): `OrderUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Order` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/orders/{id}/finalize

operationId: `orders:finalize`

Finalize Order

Finalize a draft order and synchronously attempt an off-session charge.

On success, the order transitions to `paid` and benefit grants fire
before the response returns. On failure (decline, missing payment method,
SCA challenge), the order stays in `draft` and a 4xx error is returned.

If the charge requires customer authentication (`PaymentActionRequired`),
send the customer to `https://polar.sh/<org-slug>/portal/orders/<order-id>/pay`
(`https://sandbox.polar.sh/...` in the sandbox) to authenticate and pay it in
the customer portal.

The request fails with 412 if the order is not in `draft` status.

**Scopes**: `orders:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

Request body (application/json): `OrderFinalize`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Order` |
| 402 | The charge failed, or requires customer authentication (e.g. a 3DS challenge) that can't be completed off-session. | anyOf(`PaymentFailed`, `PaymentActionRequired`) |
| 403 | Off-session charges are not enabled for this organization, or its account can't currently accept payments. | anyOf(`OffSessionChargesNotEnabled`, `OrganizationNotReadyForPayments`) |
| 404 | Order not found. | `ResourceNotFound` |
| 412 | The order is not in `draft` status. | `OrderNotDraft` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/orders/{id}/invoice

operationId: `orders:invoice`

Get Order Invoice

Get an order's invoice data.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `OrderInvoice` |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/orders/{id}/invoice

operationId: `orders:generate_invoice`

Generate Order Invoice

Trigger generation of an order's invoice.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 202 | Successful Response |  |
| 404 | Order not found. | `ResourceNotFound` |
| 409 | Order is not eligible for invoice generation (invalid status). | `OrderNotEligibleForInvoice` |
| 422 | Order is missing billing name or address. | `MissingInvoiceBillingDetails` |

## GET /v1/orders/{id}/receipt

operationId: `orders:receipt`

Get Order Receipt

Get a presigned URL to download an order's receipt PDF.

**Scopes**: `orders:read`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The order ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `OrderReceipt` |
| 202 | Receipt generation in progress. |  |
| 404 | Order not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
