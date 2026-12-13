# Twilio - Chat 1.0.0 — ChatV2User

## GET /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `FetchUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the User resource from. |
| `Sid` | path | string | yes | The SID of the User resource to fetch. This value can be either the `sid` or the `identity` of the User resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.user` |

## POST /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `UpdateUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the User resource in. |
| `Sid` | path | string | yes | The SID of the User resource to update. This value can be either the `sid` or the `identity` of the User resource to update. |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) to assign to the User. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is often used for display purposes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.user` |

## DELETE /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `DeleteUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the User resource from. |
| `Sid` | path | string | yes | The SID of the User resource to delete. This value can be either the `sid` or the `identity` of the User resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Users

operationId: `ListUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the User resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Users

operationId: `CreateUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the User resource under. |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). This value is often a username or email address. See the Identity documentation for more info. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) to assign to the new User. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new resource. This value is often used for display purposes. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.user` |
