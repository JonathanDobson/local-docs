# Twilio - Sync 1.0.0 — SyncV1SyncListItem

## GET /v1/Services/{ServiceSid}/Lists/{ListSid}/Items/{Index}

operationId: `FetchSyncListItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Item resource to fetch. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Item resource to fetch. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Index` | path | integer | yes | The index of the Sync List Item resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list.sync_list_item` |

## POST /v1/Services/{ServiceSid}/Lists/{ListSid}/Items/{Index}

operationId: `UpdateSyncListItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Item resource to update. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Item resource to update. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Index` | path | integer | yes | The index of the Sync List Item resource to update. |
| `If-Match` | header | string |  | If provided, applies this mutation if (and only if) the “revision” field of this [map item] matches the provided value. This matches the semantics of (and is implemented with) the HTTP [If-Match header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/If-Match). |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Data` | object |  | A JSON string that represents an arbitrary, schema-less object that the List Item stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | An alias for `item_ttl`. If both parameters are provided, this value is ignored. |
| `ItemTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the List Item expires (time-to-live) and is deleted. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the List Item's parent Sync List expires (time-to-live) and is deleted. This parameter can only be used when the List Item's `data` or `ttl` is updated in the same request. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list.sync_list_item` |

## DELETE /v1/Services/{ServiceSid}/Lists/{ListSid}/Items/{Index}

operationId: `DeleteSyncListItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Item resource to delete. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Item resource to delete. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Index` | path | integer | yes | The index of the Sync List Item resource to delete. |
| `If-Match` | header | string |  | If provided, applies this mutation if (and only if) the “revision” field of this [map item] matches the provided value. This matches the semantics of (and is implemented with) the HTTP [If-Match header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/If-Match). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Lists/{ListSid}/Items

operationId: `ListSyncListItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the List Item resources to read. |
| `ListSid` | path | string | yes | The SID of the Sync List with the List Items to read. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Order` | query | `sync_list_item_enum_query_result_order` |  | How to order the List Items returned by their `index` value. Can be: `asc` (ascending) or `desc` (descending) and the default is ascending. |
| `From` | query | string |  | The `index` of the first Sync List Item resource to read. See also `bounds`. |
| `Bounds` | query | `sync_list_item_enum_query_from_bound_type` |  | Whether to include the List Item referenced by the `from` parameter. Can be: `inclusive` to include the List Item referenced by the `from` parameter or `exclusive` to start with the next List Item. The default value is `inclusive`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Lists/{ListSid}/Items

operationId: `CreateSyncListItem`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the new List Item in. |
| `ListSid` | path | string | yes | The SID of the Sync List to add the new List Item to. Can be the Sync List resource's `sid` or its `unique_name`. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Data` | object | yes | A JSON string that represents an arbitrary, schema-less object that the List Item stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | An alias for `item_ttl`. If both parameters are provided, this value is ignored. |
| `ItemTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the List Item expires (time-to-live) and is deleted. |
| `CollectionTtl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the List Item's parent Sync List expires (time-to-live) and is deleted. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_list.sync_list_item` |
