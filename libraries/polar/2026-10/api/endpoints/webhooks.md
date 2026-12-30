# Polar API 2026-10 — webhooks

## GET /v1/webhooks/endpoints

operationId: `webhooks:list_webhook_endpoints`

List Webhook Endpoints

List webhook endpoints.

**Scopes**: `webhooks:read` `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_WebhookEndpoint_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/webhooks/endpoints

operationId: `webhooks:create_webhook_endpoint`

Create Webhook Endpoint

Create a webhook endpoint.

**Scopes**: `webhooks:write`

Request body (application/json): `WebhookEndpointCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Webhook endpoint created. | `WebhookEndpoint` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/webhooks/endpoints/{id}

operationId: `webhooks:get_webhook_endpoint`

Get Webhook Endpoint

Get a webhook endpoint by ID.

**Scopes**: `webhooks:read` `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The webhook endpoint ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `WebhookEndpoint` |
| 404 | Webhook endpoint not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/webhooks/endpoints/{id}

operationId: `webhooks:update_webhook_endpoint`

Update Webhook Endpoint

Update a webhook endpoint.

**Scopes**: `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The webhook endpoint ID. |

Request body (application/json): `WebhookEndpointUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Webhook endpoint updated. | `WebhookEndpoint` |
| 404 | Webhook endpoint not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/webhooks/endpoints/{id}

operationId: `webhooks:delete_webhook_endpoint`

Delete Webhook Endpoint

Delete a webhook endpoint.

**Scopes**: `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The webhook endpoint ID. |

| Response | Description | Body |
|---|---|---|
| 204 | Webhook endpoint deleted. |  |
| 404 | Webhook endpoint not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/webhooks/endpoints/{id}/secret

operationId: `webhooks:reset_webhook_endpoint_secret`

Reset Webhook Endpoint Secret

Regenerate a webhook endpoint secret.

**Scopes**: `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The webhook endpoint ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Webhook endpoint secret reset. | `WebhookEndpoint` |
| 404 | Webhook endpoint not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/webhooks/deliveries

operationId: `webhooks:list_webhook_deliveries`

List Webhook Deliveries

List webhook deliveries.

Deliveries are all the attempts to deliver a webhook event to an endpoint.

**Scopes**: `webhooks:read` `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by webhook endpoint ID. |
| `start_timestamp` | query | anyOf(string (date-time), null) |  | Filter deliveries after this timestamp. |
| `end_timestamp` | query | anyOf(string (date-time), null) |  | Filter deliveries before this timestamp. |
| `succeeded` | query | anyOf(boolean, null) |  | Filter by delivery success status. |
| `query` | query | anyOf(string, null) |  | Query to filter webhook deliveries. |
| `http_code_class` | query | anyOf(string enum: 2xx, 3xx, 4xx, 5xx, null) |  | Filter by HTTP response code class (2xx, 3xx, 4xx, 5xx). |
| `event_type` | query | anyOf(`WebhookEventType`, array of `WebhookEventType`, null) |  | Filter by webhook event type. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_WebhookDelivery_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/webhooks/events/{id}/redeliver

operationId: `webhooks:redeliver_webhook_event`

Redeliver Webhook Event

Schedule the re-delivery of a webhook event.

**Scopes**: `webhooks:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The webhook event ID. |

| Response | Description | Body |
|---|---|---|
| 202 | Webhook event re-delivery scheduled. |  |
| 404 | Webhook event not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
