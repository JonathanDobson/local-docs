# Twilio - Chat 1.0.0 — ChatV1Message

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `FetchMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to fetch the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the message to fetch belongs to. Can be the Channel's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Message resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.channel.message` |

## POST /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `UpdateMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to update the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the message belongs to. Can be the Channel's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Message resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string |  | The message to send to the channel. Can also be an empty string or `null`, which sets the value as an empty string. You can send structured data in the body by serializing it as a string. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v1.service.channel.message` |

## DELETE /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages/{Sid}

operationId: `DeleteMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to delete the resource from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the message to delete belongs to. Can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Message resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Channels/{ChannelSid}/Messages

operationId: `ListMessage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the message to read belongs to. Can be the Channel's `sid` or `unique_name`. |
| `Order` | query | `message_enum_order_type` |  | The sort order of the returned messages. Can be: `asc` (ascending) or `desc` (descending) with `asc` as the default. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to create the resource under. |
| `ChannelSid` | path | string | yes | The unique ID of the [Channel](https://www.twilio.com/docs/api/chat/rest/channels) the new resource belongs to. Can be the Channel resource's `sid` or `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Body` | string | yes | The message to send to the channel. Can also be an empty string or `null`, which sets the value as an empty string. You can send structured data in the body by serializing it as a string. |
| `From` | string |  | The [identity](https://www.twilio.com/docs/api/chat/guides/identity) of the new message's author. The default value is `system`. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v1.service.channel.message` |
