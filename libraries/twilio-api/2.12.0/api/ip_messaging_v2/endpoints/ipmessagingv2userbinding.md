# Twilio - Ip_messaging 1.0.0 — IpMessagingV2UserBinding

## GET /v2/Services/{ServiceSid}/Users/{UserSid}/Bindings

operationId: `ListUserBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `BindingType` | query | array of `user_binding_enum_binding_type` |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Services/{ServiceSid}/Users/{UserSid}/Bindings/{Sid}

operationId: `FetchUserBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.user.user_binding` |

## DELETE /v2/Services/{ServiceSid}/Users/{UserSid}/Bindings/{Sid}

operationId: `DeleteUserBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
