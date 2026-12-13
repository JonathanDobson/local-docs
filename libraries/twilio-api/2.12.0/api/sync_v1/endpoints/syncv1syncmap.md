# Twilio - Sync 1.0.0 — SyncV1SyncMap

## GET /v1/Services/{ServiceSid}/Maps/{Sid}

operationId: `FetchSyncMap`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map resource to fetch. |
| `Sid` | path | string | yes | The SID of the Sync Map resource to fetch. Can be the Sync Map's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map` |

## POST /v1/Services/{ServiceSid}/Maps/{Sid}

operationId: `UpdateSyncMap`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map resource to update. |
| `Sid` | path | string | yes | The SID of the Sync Map resource to update. Can be the Sync Map's `sid` or its `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Ttl` | integer |  | An alias for `collection_ttl`. If both parameters are provided, this value is ignored. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync Map expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map` |

## DELETE /v1/Services/{ServiceSid}/Maps/{Sid}

operationId: `DeleteSyncMap`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map resource to delete. |
| `Sid` | path | string | yes | The SID of the Sync Map resource to delete. Can be the Sync Map's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Maps

operationId: `ListSyncMap`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Maps

operationId: `CreateSyncMap`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the Sync Map in. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used as an alternative to the `sid` in the URL path to address the resource. |
| `Ttl` | integer |  | An alias for `collection_ttl`. If both parameters are provided, this value is ignored. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync Map expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_map` |
