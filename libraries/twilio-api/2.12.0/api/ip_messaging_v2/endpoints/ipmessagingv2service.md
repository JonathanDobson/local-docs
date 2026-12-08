# Twilio - Ip_messaging 1.0.0 — IpMessagingV2Service

## GET /v2/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service` |

## POST /v2/Services/{Sid}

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
| `Notifications.NewMessage.Sound` | string |  |  |
| `Notifications.NewMessage.BadgeCountEnabled` | boolean |  |  |
| `Notifications.AddedToChannel.Enabled` | boolean |  |  |
| `Notifications.AddedToChannel.Template` | string |  |  |
| `Notifications.AddedToChannel.Sound` | string |  |  |
| `Notifications.RemovedFromChannel.Enabled` | boolean |  |  |
| `Notifications.RemovedFromChannel.Template` | string |  |  |
| `Notifications.RemovedFromChannel.Sound` | string |  |  |
| `Notifications.InvitedToChannel.Enabled` | boolean |  |  |
| `Notifications.InvitedToChannel.Template` | string |  |  |
| `Notifications.InvitedToChannel.Sound` | string |  |  |
| `PreWebhookUrl` | string (uri) |  |  |
| `PostWebhookUrl` | string (uri) |  |  |
| `WebhookMethod` | string (http-method) enum: GET, POST |  |  |
| `WebhookFilters` | array of string |  |  |
| `Limits.ChannelMembers` | integer |  |  |
| `Limits.UserChannels` | integer |  |  |
| `Media.CompatibilityMessage` | string |  |  |
| `PreWebhookRetryCount` | integer |  |  |
| `PostWebhookRetryCount` | integer |  |  |
| `Notifications.LogEnabled` | boolean |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v2.service` |

## DELETE /v2/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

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
| `FriendlyName` | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v2.service` |
