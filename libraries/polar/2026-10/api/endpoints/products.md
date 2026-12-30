# Polar API 2026-10 — products

## GET /v1/products/

operationId: `products:list`

List Products

List products.

**Scopes**: `products:read` `products:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by product ID. |
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `query` | query | anyOf(string, null) |  | Filter by product name. |
| `is_archived` | query | anyOf(boolean, null) |  | Filter on archived products. |
| `is_recurring` | query | anyOf(boolean, null) |  | Filter on recurring products. If `true`, only subscriptions tiers are returned. If `false`, only one-time purchase products are returned. |
| `benefit_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter products granting specific benefit. |
| `visibility` | query | anyOf(array of `ProductVisibility`, null) |  | Filter by visibility. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `ProductSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Product_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/products/

operationId: `products:create`

Create Product

Create a product.

**Scopes**: `products:write`

Request body (application/json): `ProductCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Product created. | `Product` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/products/{id}

operationId: `products:get`

Get Product

Get a product by ID.

**Scopes**: `products:read` `products:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Product` |
| 404 | Product not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/products/{id}

operationId: `products:update`

Update Product

Update a product.

**Scopes**: `products:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

Request body (application/json): `ProductUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Product updated. | `Product` |
| 403 | You don't have the permission to update this product. | `NotPermitted` |
| 404 | Product not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/products/{id}

operationId: `products:delete`

Delete Product

Delete a product.

Only products without orders, subscriptions, trials or discounts can be deleted.
Products that are in use can only be archived.

**Scopes**: `products:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Product deleted. |  |
| 403 | You don't have the permission to delete this product. | `NotPermitted` |
| 404 | Product not found. | `ResourceNotFound` |
| 409 | Product is in use and cannot be deleted. | `ProductNotDeletable` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/products/{id}/benefits

operationId: `products:update_benefits`

Update Product Benefits

Update benefits granted by a product.

**Scopes**: `products:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

Request body (application/json): `ProductBenefitsUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Product benefits updated. | `Product` |
| 403 | You don't have the permission to update this product. | `NotPermitted` |
| 404 | Product not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
