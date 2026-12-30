# Polar API 2026-10 — discounts

## GET /v1/discounts/

operationId: `discounts:list`

List Discounts

List discounts.

**Scopes**: `discounts:read` `discounts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `query` | query | anyOf(string, null) |  | Filter by name. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `DiscountSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Discount_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/discounts/

operationId: `discounts:create`

Create Discount

Create a discount.

**Scopes**: `discounts:write`

Request body (application/json): `DiscountCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Discount created. | `Discount` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/discounts/{id}

operationId: `discounts:get`

Get Discount

Get a discount by ID.

**Scopes**: `discounts:read` `discounts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The discount ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Discount` |
| 404 | Discount not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/discounts/{id}

operationId: `discounts:update`

Update Discount

Update a discount.

**Scopes**: `discounts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The discount ID. |

Request body (application/json): `DiscountUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Discount updated. | `Discount` |
| 404 | Discount not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/discounts/{id}

operationId: `discounts:delete`

Delete Discount

Delete a discount.

**Scopes**: `discounts:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The discount ID. |

| Response | Description | Body |
|---|---|---|
| 204 | Discount deleted. |  |
| 404 | Discount not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
