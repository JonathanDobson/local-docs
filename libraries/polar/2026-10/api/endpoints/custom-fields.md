# Polar API 2026-10 — custom-fields

## GET /v1/custom-fields/

operationId: `custom-fields:list`

List Custom Fields

List custom fields.

**Scopes**: `custom_fields:read` `custom_fields:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `query` | query | anyOf(string, null) |  | Filter by custom field name or slug. |
| `type` | query | anyOf(`CustomFieldType`, array of `CustomFieldType`, null) |  | Filter by custom field type. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `CustomFieldSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_CustomField_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/custom-fields/

operationId: `custom-fields:create`

Create Custom Field

Create a custom field.

**Scopes**: `custom_fields:write`

Request body (application/json): `CustomFieldCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Custom field created. | `CustomField` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/custom-fields/{id}

operationId: `custom-fields:get`

Get Custom Field

Get a custom field by ID.

**Scopes**: `custom_fields:read` `custom_fields:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The custom field ID. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `CustomField` |
| 404 | Custom field not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/custom-fields/{id}

operationId: `custom-fields:update`

Update Custom Field

Update a custom field.

**Scopes**: `custom_fields:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The custom field ID. |

Request body (application/json): `CustomFieldUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Custom field updated. | `CustomField` |
| 404 | Custom field not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/custom-fields/{id}

operationId: `custom-fields:delete`

Delete Custom Field

Delete a custom field.

**Scopes**: `custom_fields:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The custom field ID. |

| Response | Description | Body |
|---|---|---|
| 204 | Custom field deleted. |  |
| 404 | Custom field not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
