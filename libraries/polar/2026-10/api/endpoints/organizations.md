# Polar API 2026-10 — organizations

## GET /v1/organizations/

operationId: `organizations:list`

List Organizations

List organizations.

**Scopes**: `organizations:read` `organizations:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `slug` | query | anyOf(string, null) |  | Filter by slug. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `OrganizationSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Organization_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/organizations/

operationId: `organizations:create`

Create Organization

Create an organization.

**Scopes**: `organizations:write`

Request body (application/json): `OrganizationCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Organization created. | `Organization` |
| 403 | Forbidden | `CannotCreateOrganizationError` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/organizations/{id}

operationId: `organizations:get`

Get Organization

Get an organization by ID.

**Scopes**: `organizations:read` `organizations:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Organization` |
| 404 | Organization not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/organizations/{id}

operationId: `organizations:update`

Update Organization

Update an organization.

**Scopes**: `organizations:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

Request body (application/json): `OrganizationUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Organization updated. | `Organization` |
| 403 | You don't have the permission to update this organization, or dispute auto-accept isn't enabled for it. | anyOf(`NotPermitted`, `DisputeAutoAcceptNotEnabled`) |
| 404 | Organization not found. | `ResourceNotFound` |
| 409 | Cannot enforce SSO without an enabled connection. | `SSOEnforcementRequiresConnection` |
| 422 | Validation Error | `HTTPValidationError` |
