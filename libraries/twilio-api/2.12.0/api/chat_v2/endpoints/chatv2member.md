# Twilio - Chat 1.0.0 — ChatV2Member

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `FetchMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Member resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Member resource to fetch belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Member resource to fetch. This value can be either the Member's `sid` or its `identity` value. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.member` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `UpdateMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the Member resource in. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Member resource to update belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Member resource to update. This value can be either the Member's `sid` or its `identity` value. |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) to assign to the member. The default roles are those specified on the [Service](https://www.twilio.com/docs/chat/rest/service-resource). |
| `LastConsumedMessageIndex` | integer |  | The index of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) that the Member has read within the [Channel](https://www.twilio.com/docs/chat/channels). |
| `LastConsumptionTimestamp` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) timestamp of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) read event for the Member within the [Channel](https://www.twilio.com/docs/chat/channels). |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. Note that this parameter should only be used when a Member is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.member` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members/{Sid}

operationId: `DeleteMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the Member resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Member resource to delete belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Member resource to delete. This value can be either the Member's `sid` or its `identity` value. |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Members

operationId: `ListMember`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Member resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Member resources to read belong to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Identity` | query | array of string |  | The [User](https://www.twilio.com/docs/chat/rest/user-resource)'s `identity` value of the Member resources to read. See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more details. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the Member resource under. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the new Member resource belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `X-Twilio-Webhook-Enabled` | header | `member_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string | yes | The `identity` value that uniquely identifies the new resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `RoleSid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) to assign to the member. The default roles are those specified on the [Service](https://www.twilio.com/docs/chat/rest/service-resource). |
| `LastConsumedMessageIndex` | integer |  | The index of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) in the [Channel](https://www.twilio.com/docs/chat/channels) that the Member has read. This parameter should only be used when recreating a Member from a backup/separate source. |
| `LastConsumptionTimestamp` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) timestamp of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) read event for the Member within the [Channel](https://www.twilio.com/docs/chat/channels). |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. Note that this parameter should only be used when a Member is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. The default value is `null`. Note that this parameter should only be used when a Member is being recreated from a backup/separate source and where a Member was previously updated. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.channel.member` |
