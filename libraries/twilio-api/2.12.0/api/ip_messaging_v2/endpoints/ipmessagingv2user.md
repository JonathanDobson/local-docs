# Twilio - Ip_messaging 1.0.0 — IpMessagingV2User

## GET /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `FetchUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.user` |

## POST /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `UpdateUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  |  |
| `Attributes` | string |  |  |
| `FriendlyName` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.user` |

## DELETE /v2/Services/{ServiceSid}/Users/{Sid}

operationId: `DeleteUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Users

operationId: `ListUser`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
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
| `ServiceSid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `user_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes |  |
| `RoleSid` | string |  |  |
| `Attributes` | string |  |  |
| `FriendlyName` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v2.service.user` |
