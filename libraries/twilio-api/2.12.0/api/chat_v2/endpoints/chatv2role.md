# Twilio - Chat 1.0.0 — ChatV2Role

## GET /v2/Services/{ServiceSid}/Roles/{Sid}

operationId: `FetchRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Role resource from. |
| `Sid` | path | string | yes | The SID of the Role resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.role` |

## POST /v2/Services/{ServiceSid}/Roles/{Sid}

operationId: `UpdateRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the Role resource in. |
| `Sid` | path | string | yes | The SID of the Role resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Permission` | array of string | yes | A permission that you grant to the role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. Note that the update action replaces all previously assigned permissions with those defined in the update action. To remove a permission, do not include it in the subsequent update action. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.role` |

## DELETE /v2/Services/{ServiceSid}/Roles/{Sid}

operationId: `DeleteRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the Role resource from. |
| `Sid` | path | string | yes | The SID of the Role resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Roles

operationId: `ListRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Role resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Roles

operationId: `CreateRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the Role resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `Type` | `role_enum_role_type` | yes |  |
| `Permission` | array of string | yes | A permission that you grant to the new role. Only one permission can be granted per parameter. To assign more than one permission, repeat this parameter for each permission value. The values for this parameter depend on the role's `type`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.role` |
