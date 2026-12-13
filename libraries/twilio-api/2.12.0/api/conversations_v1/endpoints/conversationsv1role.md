# Twilio - Conversations 1.0.0 — ConversationsV1Role

## GET /v1/Roles

operationId: `ListRole`

Retrieve a list of all user roles in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Roles

operationId: `CreateRole`

Create a new user role in your account's default service

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `Type` | `role_enum_role_type` | yes |  |
| `Permission` | array of string | yes | A permission that you grant to the new role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.role` |

## GET /v1/Roles/{Sid}

operationId: `FetchRole`

Fetch a user role from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Role resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.role` |

## POST /v1/Roles/{Sid}

operationId: `UpdateRole`

Update an existing user role in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Role resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Permission` | array of string | yes | A permission that you grant to the role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. Note that the update action replaces all previously assigned permissions with those defined in the update action. To remove a permission, do not include it in the subsequent update action. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.role` |

## DELETE /v1/Roles/{Sid}

operationId: `DeleteRole`

Remove a user role from your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Role resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Roles

operationId: `ListServiceRole`

Retrieve a list of all user roles in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to read the Role resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Roles

operationId: `CreateServiceRole`

Create a new user role in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to create the Role resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `Type` | `service_role_enum_role_type` | yes |  |
| `Permission` | array of string | yes | A permission that you grant to the new role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_role` |

## GET /v1/Services/{ChatServiceSid}/Roles/{Sid}

operationId: `FetchServiceRole`

Fetch a user role from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to fetch the Role resource from. |
| `Sid` | path | string | yes | The SID of the Role resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_role` |

## POST /v1/Services/{ChatServiceSid}/Roles/{Sid}

operationId: `UpdateServiceRole`

Update an existing user role in your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to update the Role resource in. |
| `Sid` | path | string | yes | The SID of the Role resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Permission` | array of string | yes | A permission that you grant to the role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. Note that the update action replaces all previously assigned permissions with those defined in the update action. To remove a permission, do not include it in the subsequent update action. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_role` |

## DELETE /v1/Services/{ChatServiceSid}/Roles/{Sid}

operationId: `DeleteServiceRole`

Remove a user role from your service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to delete the Role resource from. |
| `Sid` | path | string | yes | The SID of the Role resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
