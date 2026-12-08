# Twilio - Ip_messaging 1.0.0 — IpMessagingV1Message

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `FetchMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.channel.message` |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `UpdateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string |  |  |
| `Attributes` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.channel.message` |

## DELETE /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `DeleteMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `ListMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Order` | query | `message_enum_order_type` |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `CreateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string | yes |  |
| `From` | string |  |  |
| `Attributes` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v1.service.channel.message` |
