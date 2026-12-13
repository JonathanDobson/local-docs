# Twilio - Sync 1.0.0 — SyncV1SyncMapItem

## GET /v1/Services/{ServiceSid}/Maps/{MapSid}/Items/{Key}

operationId: `FetchSyncMapItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Item resource to fetch. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Item resource to fetch. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Key` | path | string | yes | The `key` value of the Sync Map Item resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map.sync_map_item` |

## POST /v1/Services/{ServiceSid}/Maps/{MapSid}/Items/{Key}

operationId: `UpdateSyncMapItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Item resource to update. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Item resource to update. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Key` | path | string | yes | The `key` value of the Sync Map Item resource to update. |
| `If-Match` | header | string |  | If provided, applies this mutation if (and only if) the “revision” field of this [map item] matches the provided value. This matches the semantics of (and is implemented with) the HTTP [If-Match header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/If-Match). |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Data` | object |  | A JSON string that represents an arbitrary, schema-less object that the Map Item stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | An alias for `item_ttl`. If both parameters are provided, this value is ignored. |
| `ItemTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Map Item expires (time-to-live) and is deleted. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Map Item's parent Sync Map expires (time-to-live) and is deleted. This parameter can only be used when the Map Item's `data` or `ttl` is updated in the same request. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map.sync_map_item` |

## DELETE /v1/Services/{ServiceSid}/Maps/{MapSid}/Items/{Key}

operationId: `DeleteSyncMapItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Item resource to delete. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Item resource to delete. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Key` | path | string | yes | The `key` value of the Sync Map Item resource to delete. |
| `If-Match` | header | string |  | If provided, applies this mutation if (and only if) the “revision” field of this [map item] matches the provided value. This matches the semantics of (and is implemented with) the HTTP [If-Match header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/If-Match). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Maps/{MapSid}/Items

operationId: `ListSyncMapItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Map Item resources to read. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Item resource to fetch. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Order` | query | `sync_map_item_enum_query_result_order` |  | How to order the Map Items returned by their `key` value. Can be: `asc` (ascending) or `desc` (descending) and the default is ascending. Map Items are [ordered lexicographically](https://en.wikipedia.org/wiki/Lexicographical_order) by Item key. |
| `From` | query | string |  | The `key` of the first Sync Map Item resource to read. See also `bounds`. |
| `Bounds` | query | `sync_map_item_enum_query_from_bound_type` |  | Whether to include the Map Item referenced by the `from` parameter. Can be: `inclusive` to include the Map Item referenced by the `from` parameter or `exclusive` to start with the next Map Item. The default value is `inclusive`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Maps/{MapSid}/Items

operationId: `CreateSyncMapItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the Map Item in. |
| `MapSid` | path | string | yes | The SID of the Sync Map to add the new Map Item to. Can be the Sync Map resource's `sid` or its `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Key` | string | yes | The unique, user-defined key for the Map Item. Can be up to 320 characters long. |
| `Data` | object | yes | A JSON string that represents an arbitrary, schema-less object that the Map Item stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | An alias for `item_ttl`. If both parameters are provided, this value is ignored. |
| `ItemTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Map Item expires (time-to-live) and is deleted. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Map Item's parent Sync Map expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_map.sync_map_item` |
