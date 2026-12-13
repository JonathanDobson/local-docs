# Twilio - Chat 1.0.0 — ChatV2Channel

## GET /v2/Services/{ServiceSid}/Channels/{Sid}

operationId: `FetchChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to fetch the Channel resource from. |
| `Sid` | path | string | yes | The SID of the Channel resource to fetch. This value can be either the `sid` or the `unique_name` of the Channel resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel` |

## POST /v2/Services/{ServiceSid}/Channels/{Sid}

operationId: `UpdateChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to update the Channel resource in. |
| `Sid` | path | string | yes | The SID of the Channel resource to update. This value can be either the `sid` or the `unique_name` of the Channel resource to update. |
| `X-Twilio-Webhook-Enabled` | header | `channel_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 256 characters long. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. This value must be 256 characters or less in length and unique within the Service. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. Note that this should only be used in cases where a Channel is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. |
| `CreatedBy` | string |  | The `identity` of the User that created the channel. Default is: `system`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel` |

## DELETE /v2/Services/{ServiceSid}/Channels/{Sid}

operationId: `DeleteChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the Channel resource to delete. This value can be either the `sid` or the `unique_name` of the Channel resource to delete. |
| `X-Twilio-Webhook-Enabled` | header | `channel_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services/{ServiceSid}/Channels

operationId: `ListChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to read the Channel resources from. |
| `Type` | query | array of `channel_enum_channel_type` |  | The visibility of the Channels to read. Can be: `public` or `private` and defaults to `public`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/Channels

operationId: `CreateChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) to create the Channel resource under. |
| `X-Twilio-Webhook-Enabled` | header | `channel_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the new resource. It can be up to 64 characters long. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the Channel resource's `sid` in the URL. This value must be 64 characters or less in length and be unique within the Service. |
| `Attributes` | string |  | A valid JSON string that contains application-specific data. |
| `Type` | `channel_enum_channel_type` |  |  |
| `DateCreated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was created. The default value is the current time set by the Chat service. Note that this should only be used in cases where a Channel is being recreated from a backup/separate source. |
| `DateUpdated` | string (date-time) |  | The date, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, to assign to the resource as the date it was last updated. The default value is `null`. Note that this parameter should only be used in cases where a Channel is being recreated from a backup/separate source and where a Message was previously updated. |
| `CreatedBy` | string |  | The `identity` of the User that created the channel. Default is: `system`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.channel` |
