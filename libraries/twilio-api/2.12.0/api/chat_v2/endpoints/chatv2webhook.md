# Twilio - Chat 1.0.0 — ChatV2Webhook

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks

operationId: `ListChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) with the Channel to read the resources from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Channel Webhook resources to read belong to. This value can be the Channel resource's `sid` or `unique_name`. |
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
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) with the Channel to create the Webhook resource under. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the new Channel Webhook resource belongs to. This value can be the Channel resource's `sid` or `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `channel_webhook_enum_type` | yes |  |
| `Configuration.Url` | string |  | The URL of the webhook to call using the `configuration.method`. |
| `Configuration.Method` | `channel_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The events that cause us to call the Channel Webhook. Used when `type` is `webhook`. This parameter takes only one event. To specify more than one event, repeat this parameter for each event. For the list of possible events, see [Webhook Event Triggers](https://www.twilio.com/docs/chat/webhook-events#webhook-event-trigger). |
| `Configuration.Triggers` | array of string |  | A string that will cause us to call the webhook when it is present in a message body. This parameter takes only one trigger string. To specify more than one, repeat this parameter for each trigger string up to a total of 5 trigger strings. Used only when `type` = `trigger`. |
| `Configuration.FlowSid` | string |  | The SID of the Studio [Flow](https://www.twilio.com/docs/studio/rest-api/flow) to call when an event in `configuration.filters` occurs. Used only when `type` is `studio`. |
| `Configuration.RetryCount` | integer |  | The number of times to retry the webhook if the first attempt fails. Can be an integer between 0 and 3, inclusive, and the default is 0. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service.channel.channel_webhook` |

## GET /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `FetchChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) with the Channel to fetch the Webhook resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Channel Webhook resource to fetch belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Channel Webhook resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.channel_webhook` |

## POST /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `UpdateChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) with the Channel that has the Webhook resource to update. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Channel Webhook resource to update belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Channel Webhook resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration.Url` | string |  | The URL of the webhook to call using the `configuration.method`. |
| `Configuration.Method` | `channel_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The events that cause us to call the Channel Webhook. Used when `type` is `webhook`. This parameter takes only one event. To specify more than one event, repeat this parameter for each event. For the list of possible events, see [Webhook Event Triggers](https://www.twilio.com/docs/chat/webhook-events#webhook-event-trigger). |
| `Configuration.Triggers` | array of string |  | A string that will cause us to call the webhook when it is present in a message body. This parameter takes only one trigger string. To specify more than one, repeat this parameter for each trigger string up to a total of 5 trigger strings. Used only when `type` = `trigger`. |
| `Configuration.FlowSid` | string |  | The SID of the Studio [Flow](https://www.twilio.com/docs/studio/rest-api/flow) to call when an event in `configuration.filters` occurs. Used only when `type` = `studio`. |
| `Configuration.RetryCount` | integer |  | The number of times to retry the webhook if the first attempt fails. Can be an integer between 0 and 3, inclusive, and the default is 0. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service.channel.channel_webhook` |

## DELETE /v2/Services/{ServiceSid}/Channels/{ChannelSid}/Webhooks/{Sid}

operationId: `DeleteChannelWebhook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) with the Channel to delete the Webhook resource from. |
| `ChannelSid` | path | string | yes | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Channel Webhook resource to delete belongs to. This value can be the Channel resource's `sid` or `unique_name`. |
| `Sid` | path | string | yes | The SID of the Channel Webhook resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
