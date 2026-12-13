# Superset 7.0.0rc3 — Security Roles

## GET /api/v1/security/roles/


Get a list of models

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Items from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/security/roles/


Request body (application/json): `SupersetRoleApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Item inserted | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/security/roles/_info


Get metadata information about this API resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/security/roles/search/


List roles

Fetch a paginated list of roles with user and permission IDs.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successfully retrieved roles | `RolesResponseSchema` |
| 400 | Bad request (invalid input) | object |
| 403 | Forbidden | object |

## GET /api/v1/security/roles/{pk}


Get an item model

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/security/roles/{pk}


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `SupersetRoleApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Item changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/security/roles/{pk}


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item deleted | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/security/roles/{role_id}/groups


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `role_id` | path | integer | yes |  |

Request body (application/json): `RoleGroupPutSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Role groups updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/security/roles/{role_id}/permissions


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `role_id` | path | integer | yes |  |

Request body (application/json): `RolePermissionPostSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Permissions added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/security/roles/{role_id}/permissions/


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `role_id` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | List of permissions | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/security/roles/{role_id}/users


| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `role_id` | path | integer | yes |  |

Request body (application/json): `RoleUserPutSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Role users updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
