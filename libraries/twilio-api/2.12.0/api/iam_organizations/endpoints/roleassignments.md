# Organization Public API 1.0.0 — RoleAssignments

## GET /Organizations/{OrganizationSid}/RoleAssignments

operationId: `ListRoleAssignments`

List role assignments

List role assignments for the given organization

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `PageSize` | query | integer (int32) |  |  |
| `PageToken` | query | string |  |  |
| `Identity` | query | string (Sid) |  |  |
| `Scope` | query | string (Sid) |  |  |
| `ResourceType` | query | string |  | Filter by resource type for resource-level role assignments |
| `ResourceId` | query | string |  | Filter by resource id for resource-level role assignments |

| Response | Description | Body |
|---|---|---|
| 200 | Returned list of role assignments | `PublicApiCreateRoleAssignmentResponsePage` |
| 400 | Bad request | object |
| 403 | Unauthorized | object |

## POST /Organizations/{OrganizationSid}/RoleAssignments

operationId: `CreateRoleAssignment`

Create a role assignment

Create a role assignment for the given organization

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |

Request body (application/json): `PublicApiCreateRoleAssignmentRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `PublicApiRoleAssignmentResponse` |
| 400 | Bad request or business rules violation | `TwilioServiceErrorResponse` |
| 403 | Unauthorized | `TwilioServiceErrorResponse` |

## DELETE /Organizations/{OrganizationSid}/RoleAssignments/{RoleAssignmentSid}

operationId: `DeleteRoleAssignment`

Delete a role assignment

Delete a role assignment for the given organization

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `RoleAssignmentSid` | path | string (IamRoleAssignmentSid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No content |  |
| 400 | Invalid request provided | `TwilioServiceErrorResponse` |
| 403 | Unauthorized | `TwilioServiceErrorResponse` |
