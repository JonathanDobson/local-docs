# Twilio - Ip_messaging 1.0.0 — IpMessagingV2Member

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `FetchMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.member` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `UpdateMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  |  |
| `LastConsumedMessageIndex` | integer |  |  |
| `LastConsumptionTimestamp` | string (date-time) |  |  |
| `DateCreated` | string (date-time) |  |  |
| `DateUpdated` | string (date-time) |  |  |
| `Attributes` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.channel.member` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `DeleteMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members

operationId: `ListMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `Identity` | query | array of string |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members

operationId: `CreateMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes |  |
| `RoleSid` | string |  |  |
| `LastConsumedMessageIndex` | integer |  |  |
| `LastConsumptionTimestamp` | string (date-time) |  |  |
| `DateCreated` | string (date-time) |  |  |
| `DateUpdated` | string (date-time) |  |  |
| `Attributes` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v2.service.channel.member` |
