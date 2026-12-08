# Twilio - Sync 1.0.0 — SyncV1Document

## GET /v1/Services/{ServiceSid}/Documents/{Sid}

operationId: `FetchDocument`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document resource to fetch. |
| `Sid` | path | string | yes | The SID of the Document resource to fetch. Can be the Document resource's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.document` |

## POST /v1/Services/{ServiceSid}/Documents/{Sid}

operationId: `UpdateDocument`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document resource to update. |
| `Sid` | path | string | yes | The SID of the Document resource to update. Can be the Document resource's `sid` or its `unique_name`. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Data` | object |  | A JSON string that represents an arbitrary, schema-less object that the Sync Document stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync Document expires and is deleted (time-to-live). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.document` |

## DELETE /v1/Services/{ServiceSid}/Documents/{Sid}

operationId: `DeleteDocument`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document resource to delete. |
| `Sid` | path | string | yes | The SID of the Document resource to delete. Can be the Document resource's `sid` or its `unique_name`. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Documents

operationId: `ListDocument`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Document resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Documents

operationId: `CreateDocument`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the new Document resource in. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the Sync Document |
| `Data` | object |  | A JSON string that represents an arbitrary, schema-less object that the Sync Document stores. Can be up to 16 KiB in length. |
| `Ttl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Sync Document expires and is deleted (the Sync Document's time-to-live). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.document` |
