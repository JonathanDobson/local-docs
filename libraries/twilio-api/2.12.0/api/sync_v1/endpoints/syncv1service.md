# Twilio - Sync 1.0.0 — SyncV1Service

## GET /v1/Services/{Sid}

operationId: `FetchService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `WebhookUrl` | string (uri) |  | The URL we should call when Sync objects are manipulated. |
| `FriendlyName` | string |  | A string that you assign to describe the resource. |
| `ReachabilityWebhooksEnabled` | boolean |  | Whether the service instance should call `webhook_url` when client endpoints connect to Sync. The default is `false`. |
| `AclEnabled` | boolean |  | Whether token identities in the Service must be granted access to Sync objects by using the [Permissions](https://www.twilio.com/docs/sync/api/sync-permissions) resource. |
| `ReachabilityDebouncingEnabled` | boolean |  | Whether every `endpoint_disconnected` event should occur after a configurable delay. The default is `false`, where the `endpoint_disconnected` event occurs immediately after disconnection. When `true`, intervening reconnections can prevent the `endpoint_disconnected` event. |
| `ReachabilityDebouncingWindow` | integer |  | The reachability event delay in milliseconds if `reachability_debouncing_enabled` = `true`. Must be between 1,000 and 30,000 and defaults to 5,000. This is the number of milliseconds after the last running client disconnects, and a Sync identity is declared offline, before the webhook is called if all endpoints remain offline. A reconnection from the same identity by any endpoint during this interval prevents the webhook from being called. |
| `WebhooksFromRestEnabled` | boolean |  | Whether the Service instance should call `webhook_url` when the REST API is used to update Sync objects. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Service resource to delete. |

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
| `FriendlyName` | string |  | A string that you assign to describe the resource. |
| `WebhookUrl` | string (uri) |  | The URL we should call when Sync objects are manipulated. |
| `ReachabilityWebhooksEnabled` | boolean |  | Whether the service instance should call `webhook_url` when client endpoints connect to Sync. The default is `false`. |
| `AclEnabled` | boolean |  | Whether token identities in the Service must be granted access to Sync objects by using the [Permissions](https://www.twilio.com/docs/sync/api/sync-permissions) resource. |
| `ReachabilityDebouncingEnabled` | boolean |  | Whether every `endpoint_disconnected` event should occur after a configurable delay. The default is `false`, where the `endpoint_disconnected` event occurs immediately after disconnection. When `true`, intervening reconnections can prevent the `endpoint_disconnected` event. |
| `ReachabilityDebouncingWindow` | integer |  | The reachability event delay in milliseconds if `reachability_debouncing_enabled` = `true`. Must be between 1,000 and 30,000 and defaults to 5,000. This is the number of milliseconds after the last running client disconnects, and a Sync identity is declared offline, before the `webhook_url` is called if all endpoints remain offline. A reconnection from the same identity by any endpoint during this interval prevents the call to `webhook_url`. |
| `WebhooksFromRestEnabled` | boolean |  | Whether the Service instance should call `webhook_url` when the REST API is used to update Sync objects. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service` |
