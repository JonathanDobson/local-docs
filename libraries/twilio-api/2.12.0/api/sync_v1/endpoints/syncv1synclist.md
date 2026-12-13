# Twilio - Sync 1.0.0 — SyncV1SyncList

## GET /v1/Services/{ServiceSid}/Lists/{Sid}

operationId: `FetchSyncList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List resource to fetch. |
| `Sid` | path | string | yes | The SID of the Sync List resource to fetch. Can be the Sync List resource's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list` |

## POST /v1/Services/{ServiceSid}/Lists/{Sid}

operationId: `UpdateSyncList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List resource to update. |
| `Sid` | path | string | yes | The SID of the Sync List resource to update. Can be the Sync List resource's `sid` or its `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Ttl` | integer |  | An alias for `collection_ttl`. If both are provided, this value is ignored. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync List expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list` |

## DELETE /v1/Services/{ServiceSid}/Lists/{Sid}

operationId: `DeleteSyncList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List resource to delete. |
| `Sid` | path | string | yes | The SID of the Sync List resource to delete. Can be the Sync List resource's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Lists

operationId: `ListSyncList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Lists

operationId: `CreateSyncList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the new Sync List in. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be unique within its Service and it can be up to 320 characters long. The `unique_name` value can be used as an alternative to the `sid` in the URL path to address the resource. |
| `Ttl` | integer |  | Alias for collection_ttl. If both are provided, this value is ignored. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync List expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_list` |
