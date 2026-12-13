# Twilio - Ip_messaging 1.0.0 — IpMessagingV2Message

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `FetchMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.message` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `UpdateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string |  |  |
| `Attributes` | string |  |  |
| `DateCreated` | string (date-time) |  |  |
| `DateUpdated` | string (date-time) |  |  |
| `LastUpdatedBy` | string |  |  |
| `From` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.message` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `DeleteMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `ListMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Order` | query | `message_enum_order_type` |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `CreateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `From` | string |  |  |
| `Attributes` | string |  |  |
| `DateCreated` | string (date-time) |  |  |
| `DateUpdated` | string (date-time) |  |  |
| `LastUpdatedBy` | string |  |  |
| `Body` | string |  |  |
| `MediaSid` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v2.service.channel.message` |
