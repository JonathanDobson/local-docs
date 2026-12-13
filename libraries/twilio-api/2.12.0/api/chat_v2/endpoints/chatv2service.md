# Twilio - Chat 1.0.0 — ChatV2Service

## GET /v2/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service` |

## POST /v2/Services/{Sid}

operationId: `UpdateService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. |
| `DefaultServiceRoleSid` | string |  | The service role assigned to users when they are added to the service. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `DefaultChannelRoleSid` | string |  | The channel role assigned to users when they are added to a channel. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `DefaultChannelCreatorRoleSid` | string |  | The channel role assigned to a channel creator when they join a new channel. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `ReadStatusEnabled` | boolean |  | Whether to enable the [Message Consumption Horizon](https://www.twilio.com/docs/chat/consumption-horizon) feature. The default is `true`. |
| `ReachabilityEnabled` | boolean |  | Whether to enable the [Reachability Indicator](https://www.twilio.com/docs/chat/reachability-indicator) for this Service instance. The default is `false`. |
| `TypingIndicatorTimeout` | integer |  | How long in seconds after a `started typing` event until clients should assume that user is no longer typing, even if no `ended typing` message was received. The default is 5 seconds. |
| `ConsumptionReportInterval` | integer |  | DEPRECATED. The interval in seconds between consumption reports submission batches from client endpoints. |
| `Notifications.NewMessage.Enabled` | boolean |  | Whether to send a notification when a new message is added to a channel. The default is `false`. |
| `Notifications.NewMessage.Template` | string |  | The template to use to create the notification text displayed when a new message is added to a channel and `notifications.new_message.enabled` is `true`. |
| `Notifications.NewMessage.Sound` | string |  | The name of the sound to play when a new message is added to a channel and `notifications.new_message.enabled` is `true`. |
| `Notifications.NewMessage.BadgeCountEnabled` | boolean |  | Whether the new message badge is enabled. The default is `false`. |
| `Notifications.AddedToChannel.Enabled` | boolean |  | Whether to send a notification when a member is added to a channel. The default is `false`. |
| `Notifications.AddedToChannel.Template` | string |  | The template to use to create the notification text displayed when a member is added to a channel and `notifications.added_to_channel.enabled` is `true`. |
| `Notifications.AddedToChannel.Sound` | string |  | The name of the sound to play when a member is added to a channel and `notifications.added_to_channel.enabled` is `true`. |
| `Notifications.RemovedFromChannel.Enabled` | boolean |  | Whether to send a notification to a user when they are removed from a channel. The default is `false`. |
| `Notifications.RemovedFromChannel.Template` | string |  | The template to use to create the notification text displayed to a user when they are removed from a channel and `notifications.removed_from_channel.enabled` is `true`. |
| `Notifications.RemovedFromChannel.Sound` | string |  | The name of the sound to play to a user when they are removed from a channel and `notifications.removed_from_channel.enabled` is `true`. |
| `Notifications.InvitedToChannel.Enabled` | boolean |  | Whether to send a notification when a user is invited to a channel. The default is `false`. |
| `Notifications.InvitedToChannel.Template` | string |  | The template to use to create the notification text displayed when a user is invited to a channel and `notifications.invited_to_channel.enabled` is `true`. |
| `Notifications.InvitedToChannel.Sound` | string |  | The name of the sound to play when a user is invited to a channel and `notifications.invited_to_channel.enabled` is `true`. |
| `PreWebhookUrl` | string (uri) |  | The URL for pre-event webhooks, which are called by using the `webhook_method`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `PostWebhookUrl` | string (uri) |  | The URL for post-event webhooks, which are called by using the `webhook_method`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `WebhookMethod` | string (http-method) enum: GET, POST |  | The HTTP method to use for calls to the `pre_webhook_url` and `post_webhook_url` webhooks. Can be: `POST` or `GET` and the default is `POST`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `WebhookFilters` | array of string |  | The list of webhook events that are enabled for this Service instance. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `Limits.ChannelMembers` | integer |  | The maximum number of Members that can be added to Channels within this Service. Can be up to 1,000. |
| `Limits.UserChannels` | integer |  | The maximum number of Channels Users can be a Member of within this Service. Can be up to 1,000. |
| `Media.CompatibilityMessage` | string |  | The message to send when a media message has no text. Can be used as placeholder message. |
| `PreWebhookRetryCount` | integer |  | The number of times to retry a call to the `pre_webhook_url` if the request times out (after 5 seconds) or it receives a 429, 503, or 504 HTTP response. Default retry count is 0 times, which means the call won't be retried. |
| `PostWebhookRetryCount` | integer |  | The number of times to retry a call to the `post_webhook_url` if the request times out (after 5 seconds) or it receives a 429, 503, or 504 HTTP response. The default is 0, which means the call won't be retried. |
| `Notifications.LogEnabled` | boolean |  | Whether to log notifications. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v2.service` |

## DELETE /v2/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/Services

operationId: `ListService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services

operationId: `CreateService`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the new resource. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `chat.v2.service` |
