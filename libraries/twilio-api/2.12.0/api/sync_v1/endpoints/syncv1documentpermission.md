# Twilio - Sync 1.0.0 — SyncV1DocumentPermission

## GET /v1/Services/{ServiceSid}/Documents/{DocumentSid}/Permissions/{Identity}

operationId: `FetchDocumentPermission`

Fetch a specific Sync Document Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document Permission resource to fetch. |
| `DocumentSid` | path | string | yes | The SID of the Sync Document with the Document Permission resource to fetch. Can be the Document resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Document Permission resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.document.document_permission` |

## POST /v1/Services/{ServiceSid}/Documents/{DocumentSid}/Permissions/{Identity}

operationId: `UpdateDocumentPermission`

Update an identity's access to a specific Sync Document.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document Permission resource to update. |
| `DocumentSid` | path | string | yes | The SID of the Sync Document with the Document Permission resource to update. Can be the Document resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Document Permission resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Read` | boolean | yes | Whether the identity can read the Sync Document. Default value is `false`. |
| `Write` | boolean | yes | Whether the identity can update the Sync Document. Default value is `false`. |
| `Manage` | boolean | yes | Whether the identity can delete the Sync Document. Default value is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.document.document_permission` |

## DELETE /v1/Services/{ServiceSid}/Documents/{DocumentSid}/Permissions/{Identity}

operationId: `DeleteDocumentPermission`

Delete a specific Sync Document Permission.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document Permission resource to delete. |
| `DocumentSid` | path | string | yes | The SID of the Sync Document with the Document Permission resource to delete. Can be the Document resource's `sid` or its `unique_name`. |
| `Identity` | path | string | yes | The application-defined string that uniquely identifies the User's Document Permission resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Documents/{DocumentSid}/Permissions

operationId: `ListDocumentPermission`

Retrieve a list of all Permissions applying to a Sync Document.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document Permission resources to read. |
| `DocumentSid` | path | string | yes | The SID of the Sync Document with the Document Permission resources to read. Can be the Document resource's `sid` or its `unique_name`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
