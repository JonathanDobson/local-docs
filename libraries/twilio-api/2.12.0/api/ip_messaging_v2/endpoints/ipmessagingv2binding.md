# Twilio - Ip_messaging 1.0.0 — IpMessagingV2Binding

## GET /v2/Services/{ServiceSid}/Bindings

operationId: `ListBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `BindingType` | query | array of `binding_enum_binding_type` |  |  |
| `Identity` | query | array of string |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Services/{ServiceSid}/Bindings/{Sid}

operationId: `FetchBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.binding` |

## DELETE /v2/Services/{ServiceSid}/Bindings/{Sid}

operationId: `DeleteBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
