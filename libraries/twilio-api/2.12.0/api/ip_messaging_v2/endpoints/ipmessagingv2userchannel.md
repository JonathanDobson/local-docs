# Twilio - Ip_messaging 1.0.0 — IpMessagingV2UserChannel

## GET /v2/Services/{ServiceSid}/Users/{UserSid}/Channels

operationId: `ListUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Services/{ServiceSid}/Users/{UserSid}/Channels/{ChannelSid}

operationId: `FetchUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.user.user_channel` |

## POST /v2/Services/{ServiceSid}/Users/{UserSid}/Channels/{ChannelSid}

operationId: `UpdateUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NotificationLevel` | `user_channel_enum_notification_level` |  |  |
| `LastConsumedMessageIndex` | integer |  |  |
| `LastConsumptionTimestamp` | string (date-time) |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service.user.user_channel` |

## DELETE /v2/Services/{ServiceSid}/Users/{UserSid}/Channels/{ChannelSid}

operationId: `DeleteUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `ChannelSid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
