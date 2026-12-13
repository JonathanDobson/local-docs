# Twilio - Sync 1.0.0 — SyncV1SyncMapPermission

## GET /v1/Services/{ServiceSid}/Maps/{MapSid}/Permissions/{Identity}

operationId: `FetchSyncMapPermission`

Fetch a specific Sync Map Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Permission resource to fetch. Can be the Service's `sid` value or `default`. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Permission resource to fetch. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync Map Permission resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map.sync_map_permission` |

## POST /v1/Services/{ServiceSid}/Maps/{MapSid}/Permissions/{Identity}

operationId: `UpdateSyncMapPermission`

Update an identity's access to a specific Sync Map.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Permission resource to update. Can be the Service's `sid` value or `default`. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Permission resource to update. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync Map Permission resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Read` | boolean | yes | Whether the identity can read the Sync Map and its Items. Default value is `false`. |
| `Write` | boolean | yes | Whether the identity can create, update, and delete Items in the Sync Map. Default value is `false`. |
| `Manage` | boolean | yes | Whether the identity can delete the Sync Map. Default value is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_map.sync_map_permission` |

## DELETE /v1/Services/{ServiceSid}/Maps/{MapSid}/Permissions/{Identity}

operationId: `DeleteSyncMapPermission`

Delete a specific Sync Map Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Permission resource to delete. Can be the Service's `sid` value or `default`. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Sync Map Permission resource to delete. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync Map Permission resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Maps/{MapSid}/Permissions

operationId: `ListSyncMapPermission`

Retrieve a list of all Permissions applying to a Sync Map.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Map Permission resources to read. Can be the Service's `sid` value or `default`. |
| `MapSid` | path | string | yes | The SID of the Sync Map with the Permission resources to read. Can be the Sync Map resource's `sid` or its `unique_name`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
