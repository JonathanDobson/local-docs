# Polar API 2026-10 — checkouts

## GET /v1/checkouts/

operationId: `checkouts:list`

List Checkout Sessions

List checkout sessions.

**Scopes**: `checkouts:read` `checkouts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by customer external ID. |
| `status` | query | anyOf(`CheckoutStatus`, array of `CheckoutStatus`, null) |  | Filter by checkout session status. |
| `query` | query | anyOf(string, null) |  | Filter by customer email. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CheckoutSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Checkout_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/checkouts/

operationId: `checkouts:create`

Create Checkout Session

Create a checkout session.

**Scopes**: `checkouts:write`

Request body (application/json): `CheckoutCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Checkout session created. | `Checkout` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/checkouts/{id}

operationId: `checkouts:get`

Get Checkout Session

Get a checkout session by ID.

**Scopes**: `checkouts:read` `checkouts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The checkout session ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Checkout` |
| 404 | Checkout session not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/checkouts/{id}

operationId: `checkouts:update`

Update Checkout Session

Update a checkout session.

**Scopes**: `checkouts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The checkout session ID. |

Request body (application/json): `CheckoutUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Checkout session updated. | `Checkout` |
| 404 | Checkout session not found. | `ResourceNotFound` |
| 403 | The checkout is expired, the customer already has an active subscription, or the organization is not ready to accept payments. | `CheckoutForbiddenError` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/checkouts/client/{client_secret}

operationId: `checkouts:client_get`

Get Checkout Session from Client

Get a checkout session by client secret.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_secret` | path | string | yes | The checkout session client secret. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CheckoutPublic` |
| 403 | The organization is not allowed to accept payments. | `NotPermitted` |
| 404 | Checkout session not found. | `ResourceNotFound` |
| 410 | The checkout session is expired. | `ExpiredCheckoutError` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/checkouts/client/{client_secret}

operationId: `checkouts:client_update`

Update Checkout Session from Client

Update a checkout session by client secret.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_secret` | path | string | yes | The checkout session client secret. |

Request body (application/json): `CheckoutUpdatePublic`

| Response | Description | Body |
|---|---|---|
| 200 | Checkout session updated. | `CheckoutPublic` |
| 404 | Checkout session not found. | `ResourceNotFound` |
| 403 | The checkout is expired, the customer already has an active subscription, or the organization is not ready to accept payments. | `CheckoutForbiddenError` |
| 409 | The checkout session is being processed. | `CheckoutLocked` |
| 410 | The checkout session is expired. | `ExpiredCheckoutError` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/checkouts/client/{client_secret}/confirm

operationId: `checkouts:client_confirm`

Confirm Checkout Session from Client

Confirm a checkout session by client secret.

Orders and subscriptions will be processed.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `client_secret` | path | string | yes | The checkout session client secret. |

Request body (application/json): `CheckoutConfirmStripe`

| Response | Description | Body |
|---|---|---|
| 200 | Checkout session confirmed. | `CheckoutPublicConfirmed` |
| 400 | The payment failed. | `PaymentError` |
| 404 | Checkout session not found. | `ResourceNotFound` |
| 403 | The checkout is expired, the customer already has an active subscription, or the organization is not ready to accept payments. | `CheckoutForbiddenError` |
| 409 | The checkout session is being processed. | `CheckoutLocked` |
| 410 | The checkout session is expired. | `ExpiredCheckoutError` |
| 422 | Validation Error | `HTTPValidationError` |
