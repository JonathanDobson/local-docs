# Twilio - Chat 1.0.0 — ChatV2UserChannel

## GET /v2/Services/{ServiceSid}/Users/{UserSid}/Channels

operationId: `ListUserChannel`

List all Channels for a given User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the User Channel resources from. |
| `UserSid` | path | string | yes | The SID of the [User](https://www.twilio.com/docs/chat/rest/user-resource) to read the User Channel resources from. This value can be either the `sid` or the `identity` of the User resource. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the User Channel resource from. |
| `UserSid` | path | string | yes | The SID of the [User](https://www.twilio.com/docs/chat/rest/user-resource) to fetch the User Channel resource from. This value can be either the `sid` or the `identity` of the User resource. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) that has the User Channel to fetch. This value can be either the `sid` or the `unique_name` of the Channel to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.user.user_channel` |

## POST /v2/Services/{ServiceSid}/Users/{UserSid}/Channels/{ChannelSid}

operationId: `UpdateUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the User Channel resource in. |
| `UserSid` | path | string | yes | The SID of the [User](https://www.twilio.com/docs/chat/rest/user-resource) to update the User Channel resource from. This value can be either the `sid` or the `identity` of the User resource. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) with the User Channel resource to update. This value can be the Channel resource's `sid` or `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NotificationLevel` | `user_channel_enum_notification_level` |  |  |
| `LastConsumedMessageIndex` | integer |  | The index of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) in the [Channel](https://www.twilio.com/docs/chat/channels) that the Member has read. |
| `LastConsumptionTimestamp` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) timestamp of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) read event for the Member within the [Channel](https://www.twilio.com/docs/chat/channels). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.user.user_channel` |

## DELETE /v2/Services/{ServiceSid}/Users/{UserSid}/Channels/{ChannelSid}

operationId: `DeleteUserChannel`

Removes User from selected Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `UserSid` | path | string | yes | The SID of the [User](https://www.twilio.com/docs/api/chat/rest/users) to read the User Channel resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the resource belongs to. |
| `X-Twilio-Webhook-Enabled` | header | `user_channel_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
