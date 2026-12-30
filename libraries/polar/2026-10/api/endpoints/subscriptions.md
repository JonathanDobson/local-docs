# Polar API 2026-10 — subscriptions

## GET /v1/subscriptions/

operationId: `subscriptions:list`

List Subscriptions

List subscriptions.

**Scopes**: `subscriptions:read` `subscriptions:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `product_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer ID. |
| `external_customer_id` | query | anyOf(string, array of string, null) |  | Filter by customer external ID. |
| `discount_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by discount ID. |
| `active` | query | anyOf(boolean, null) |  | Filter by active or inactive subscription. |
| `status` | query | anyOf(`SubscriptionStatus`, array of `SubscriptionStatus`, null) |  | Filter by subscription status. |
| `cancel_at_period_end` | query | anyOf(boolean, null) |  | Filter by subscriptions that are set to cancel at period end. |
| `customer_cancellation_reason` | query | anyOf(`CustomerCancellationReason`, array of `CustomerCancellationReason`, null) |  | Filter by customer cancellation reason. |
| `canceled_at_after` | query | anyOf(string (date-time), null) |  | Filter by cancellation date (after or equal to). |
| `canceled_at_before` | query | anyOf(string (date-time), null) |  | Filter by cancellation date (before or equal to). |
| `started_after` | query | anyOf(string (date-time), null) |  | Only include subscriptions started after this date. |
| `started_before` | query | anyOf(string (date-time), null) |  | Only include subscriptions started before this date. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `SubscriptionSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Subscription_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/subscriptions/

operationId: `subscriptions:create`

Create Subscription

Create a subscription programmatically.

This endpoint only allows to create subscription on free products.
For paid products, use the checkout flow.

No initial order will be created and no confirmation email will be sent.

**Scopes**: `subscriptions:write`

Request body (application/json): anyOf(`SubscriptionCreateCustomer`, `SubscriptionCreateExternalCustomer`)

| Response | Description | Body |
|---|---|---|
| 201 | Subscription created. | `Subscription` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/subscriptions/{id}

operationId: `subscriptions:get`

Get Subscription

Get a subscription by ID.

**Scopes**: `subscriptions:read` `subscriptions:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Subscription` |
| 404 | Subscription not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/subscriptions/{id}

operationId: `subscriptions:update`

Update Subscription

Update a subscription.

**Scopes**: `subscriptions:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

Request body (application/json): `SubscriptionUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Subscription updated. | `Subscription` |
| 402 | The charge failed, or requires customer authentication that can't be completed off-session. | anyOf(`PaymentFailed`, `PaymentActionRequired`) |
| 403 | Subscription is already canceled or will be at the end of the period, is not active, or the organization is not ready to renew subscriptions. | anyOf(`AlreadyCanceledSubscription`, `InactiveSubscription`, `PaymentNotReady`) |
| 404 | Subscription not found. | `ResourceNotFound` |
| 409 | Subscription is pending an update, or is not scheduled to be canceled. | anyOf(`SubscriptionLocked`, `SubscriptionNotScheduledToCancel`) |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/subscriptions/{id}

operationId: `subscriptions:revoke`

Revoke Subscription

Revoke a subscription, i.e cancel immediately.

**Scopes**: `subscriptions:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The subscription ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Subscription revoked. | `Subscription` |
| 403 | This subscription is already revoked. | `AlreadyCanceledSubscription` |
| 404 | Subscription not found. | `ResourceNotFound` |
| 409 | Subscription is pending an update. | `SubscriptionLocked` |
| 422 | Validation Error | `HTTPValidationError` |
