# Organization Public API 1.0.0 — SCIM

## GET /Organizations/{OrganizationSid}/scim/Users

operationId: `ListOrganizationUsers`

List SCIM Users

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `filter` | query | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | List of users | `ScimUserPage` |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 429 | Too many requests | `ScimError` |

## POST /Organizations/{OrganizationSid}/scim/Users

operationId: `CreateOrganizationUser`

Create SCIM User

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |

Request body (application/json): `ScimUser`

Request body (application/scim+json): `ScimUser`

| Response | Description | Body |
|---|---|---|
| 201 | Created User | `ScimUser` |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 404 | Not found | `ScimError` |
| 429 | Too many requests | `ScimError` |

## GET /Organizations/{OrganizationSid}/scim/Users/{UserSid}

operationId: `FetchOrganizationUser`

Get SCIM User

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `UserSid` | path | string (UserSid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | User | `ScimUser` |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 404 | Not found | `ScimError` |
| 429 | Too many requests | `ScimError` |

## PUT /Organizations/{OrganizationSid}/scim/Users/{UserSid}

operationId: `UpdateOrganizationUser`

Update SCIM User

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `If-Match` | header | string |  |  |
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `UserSid` | path | string (UserSid) | yes |  |

Request body (application/json): `ScimUser`

Request body (application/scim+json): `ScimUser`

| Response | Description | Body |
|---|---|---|
| 200 | User object with updated attributes | `ScimUser` |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 404 | Not found | `ScimError` |
| 409 | Version conflict | `ScimError` |
| 429 | Too many requests | `ScimError` |

## PATCH /Organizations/{OrganizationSid}/scim/Users/{UserSid}

operationId: `PatchOrganizationUser`

Patch SCIM User

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `If-Match` | header | string |  |  |
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `UserSid` | path | string (UserSid) | yes |  |

Request body (application/json): `ScimPatchRequest`

Request body (application/scim+json): `ScimPatchRequest`

| Response | Description | Body |
|---|---|---|
| 200 | User object with updated attributes | `ScimUser` |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 404 | Not found | `ScimError` |
| 409 | Version conflict | `ScimError` |
| 429 | Too many requests | `ScimError` |

## DELETE /Organizations/{OrganizationSid}/scim/Users/{UserSid}

operationId: `DeleteOrganizationUser`

Delete SCIM User

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `UserSid` | path | string (UserSid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No content |  |
| 400 | Bad request or business rules violation | `ScimError` |
| 401 | Unauthorized | `ScimError` |
| 403 | Forbidden | `ScimError` |
| 404 | Not found | `ScimError` |
| 429 | Too many requests | `ScimError` |
