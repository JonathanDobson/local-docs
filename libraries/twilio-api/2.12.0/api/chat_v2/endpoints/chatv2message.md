# Twilio - Chat 1.0.0 — ChatV2Message

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `FetchMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Message resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Message resource to fetch belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Message resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.message` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `UpdateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the Message resource in. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Message resource to update belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Message resource to update. |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string |  | The message to send to the channel. Can be an empty string or `null`, which sets the value as an empty string. You can send structured data in the body by serializing it as a string. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. This parameter should only be used when a Chat's history is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. |
| `LastUpdatedBy` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the User who last updated the Message, if applicable. |
| `From` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the message's author. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.message` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `DeleteMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the Message resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Message resource to delete belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Message resource to delete. |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `ListMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Message resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Message resource to read belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Order` | query | `message_enum_order_type` |  | The sort order of the returned messages. Can be: `asc` (ascending) or `desc` (descending) with `asc` as the default. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the Message resource under. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the new Message resource belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `X-Twilio-Webhook-Enabled` | header | `message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `From` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the new message's author. The default value is `system`. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. This parameter should only be used when a Chat's history is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. |
| `LastUpdatedBy` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the User who last updated the Message, if applicable. |
| `Body` | string |  | The message to send to the channel. Can be an empty string or `null`, which sets the value as an empty string. You can send structured data in the body by serializing it as a string. |
| `MediaSid` | string |  | The SID of the [Media](https://www.twilio.com/docs/chat/rest/media) to attach to the new Message. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.channel.message` |
