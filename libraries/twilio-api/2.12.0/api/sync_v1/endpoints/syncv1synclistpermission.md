# Twilio - Sync 1.0.0 — SyncV1SyncListPermission

## GET /v1/Services/{ServiceSid}/Lists/{ListSid}/Permissions/{Identity}

operationId: `FetchSyncListPermission`

Fetch a specific Sync List Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Permission resource to fetch. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Permission resource to fetch. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync List Permission resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list.sync_list_permission` |

## POST /v1/Services/{ServiceSid}/Lists/{ListSid}/Permissions/{Identity}

operationId: `UpdateSyncListPermission`

Update an identity's access to a specific Sync List.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Permission resource to update. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Permission resource to update. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync List Permission resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Read` | boolean | yes | Whether the identity can read the Sync List and its Items. Default value is `false`. |
| `Write` | boolean | yes | Whether the identity can create, update, and delete Items in the Sync List. Default value is `false`. |
| `Manage` | boolean | yes | Whether the identity can delete the Sync List. Default value is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_list.sync_list_permission` |

## DELETE /v1/Services/{ServiceSid}/Lists/{ListSid}/Permissions/{Identity}

operationId: `DeleteSyncListPermission`

Delete a specific Sync List Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Permission resource to delete. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Permission resource to delete. Can be the Sync List resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Sync List Permission resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Lists/{ListSid}/Permissions

operationId: `ListSyncListPermission`

Retrieve a list of all Permissions applying to a Sync List.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync List Permission resources to read. |
| `ListSid` | path | string | yes | The SID of the Sync List with the Sync List Permission resources to read. Can be the Sync List resource's `sid` or its `unique_name`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
