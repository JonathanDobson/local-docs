# Twilio - Chat 1.0.0 — ChatV2Binding

## GET /v2/Services/{ServiceSid}/Bindings

operationId: `ListBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Binding resources from. |
| `BindingType` | query | array of `binding_enum_binding_type` |  | The push technology used by the Binding resources to read. Can be: `apn`, `gcm`, or `fcm`. See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/chat/rest/user-resource)'s `identity` value of the resources to read. See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more details. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Binding resource from. |
| `Sid` | path | string | yes | The SID of the Binding resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.binding` |

## DELETE /v2/Services/{ServiceSid}/Bindings/{Sid}

operationId: `DeleteBinding`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the Binding resource from. |
| `Sid` | path | string | yes | The SID of the Binding resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
