# Twilio - Ip_messaging 1.0.0 — IpMessagingV1Service

## GET /v1/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  |  |
| `DefaultServiceRoleSid` | string |  |  |
| `DefaultChannelRoleSid` | string |  |  |
| `DefaultChannelCreatorRoleSid` | string |  |  |
| `ReadStatusEnabled` | boolean |  |  |
| `ReachabilityEnabled` | boolean |  |  |
| `TypingIndicatorTimeout` | integer |  |  |
| `ConsumptionReportInterval` | integer |  |  |
| `Notifications.NewMessage.Enabled` | boolean |  |  |
| `Notifications.NewMessage.Template` | string |  |  |
| `Notifications.AddedToChannel.Enabled` | boolean |  |  |
| `Notifications.AddedToChannel.Template` | string |  |  |
| `Notifications.RemovedFromChannel.Enabled` | boolean |  |  |
| `Notifications.RemovedFromChannel.Template` | string |  |  |
| `Notifications.InvitedToChannel.Enabled` | boolean |  |  |
| `Notifications.InvitedToChannel.Template` | string |  |  |
| `PreWebhookUrl` | string (uri) |  |  |
| `PostWebhookUrl` | string (uri) |  |  |
| `WebhookMethod` | string (http-method) enum: GET, POST |  |  |
| `WebhookFilters` | array of string |  |  |
| `Webhooks.OnMessageSend.Url` | string (uri) |  |  |
| `Webhooks.OnMessageSend.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMessageUpdate.Url` | string (uri) |  |  |
| `Webhooks.OnMessageUpdate.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMessageRemove.Url` | string (uri) |  |  |
| `Webhooks.OnMessageRemove.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelAdd.Url` | string (uri) |  |  |
| `Webhooks.OnChannelAdd.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelDestroy.Url` | string (uri) |  |  |
| `Webhooks.OnChannelDestroy.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelUpdate.Url` | string (uri) |  |  |
| `Webhooks.OnChannelUpdate.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMemberAdd.Url` | string (uri) |  |  |
| `Webhooks.OnMemberAdd.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMemberRemove.Url` | string (uri) |  |  |
| `Webhooks.OnMemberRemove.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMessageSent.Url` | string (uri) |  |  |
| `Webhooks.OnMessageSent.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMessageUpdated.Url` | string (uri) |  |  |
| `Webhooks.OnMessageUpdated.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMessageRemoved.Url` | string (uri) |  |  |
| `Webhooks.OnMessageRemoved.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelAdded.Url` | string (uri) |  |  |
| `Webhooks.OnChannelAdded.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelDestroyed.Url` | string (uri) |  |  |
| `Webhooks.OnChannelDestroyed.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnChannelUpdated.Url` | string (uri) |  |  |
| `Webhooks.OnChannelUpdated.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMemberAdded.Url` | string (uri) |  |  |
| `Webhooks.OnMemberAdded.Method` | string (http-method) enum: GET, POST |  |  |
| `Webhooks.OnMemberRemoved.Url` | string (uri) |  |  |
| `Webhooks.OnMemberRemoved.Method` | string (http-method) enum: GET, POST |  |  |
| `Limits.ChannelMembers` | integer |  |  |
| `Limits.UserChannels` | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services

operationId: `ListService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v1.service` |
