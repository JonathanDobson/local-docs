# Twilio - Ip_messaging 1.0.0 — IpMessagingV2Webhook

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks

operationId: `ListChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 5, and the maximum is 5. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks

operationId: `CreateChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `channel_webhook_enum_type` | yes |  |
| `Configuration.Url` | string |  |  |
| `Configuration.Method` | `channel_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  |  |
| `Configuration.Triggers` | array of string |  |  |
| `Configuration.FlowSid` | string |  |  |
| `Configuration.RetryCount` | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v2.service.channel.channel_webhook` |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `FetchChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.channel_webhook` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `UpdateChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration.Url` | string |  |  |
| `Configuration.Method` | `channel_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  |  |
| `Configuration.Triggers` | array of string |  |  |
| `Configuration.FlowSid` | string |  |  |
| `Configuration.RetryCount` | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.channel_webhook` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `DeleteChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
