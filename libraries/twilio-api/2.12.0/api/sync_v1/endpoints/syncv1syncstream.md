# Twilio - Sync 1.0.0 — SyncV1SyncStream

## GET /v1/Services/{ServiceSid}/Streams/{Sid}

operationId: `FetchSyncStream`

Fetch a specific Stream.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Stream resource to fetch. |
| `Sid` | path | string | yes | The SID of the Stream resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_stream` |

## POST /v1/Services/{ServiceSid}/Streams/{Sid}

operationId: `UpdateSyncStream`

Update a specific Stream.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Stream resource to update. |
| `Sid` | path | string | yes | The SID of the Stream resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Ttl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Stream expires and is deleted (time-to-live). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `sync.v1.service.sync_stream` |

## DELETE /v1/Services/{ServiceSid}/Streams/{Sid}

operationId: `DeleteSyncStream`

Delete a specific Stream.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Sync Stream resource to delete. |
| `Sid` | path | string | yes | The SID of the Stream resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Streams

operationId: `ListSyncStream`

Retrieve a list of all Streams in a Service Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) with the Stream resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Streams

operationId: `CreateSyncStream`

Create a new Stream.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the new Stream in. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. This value must be unique within its Service and it can be up to 320 characters long. The `unique_name` value can be used as an alternative to the `sid` in the URL path to address the resource. |
| `Ttl` | integer |  | How long, [in seconds](https://www.twilio.com/docs/sync/limits#sync-payload-limits), before the Stream expires and is deleted (time-to-live). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_stream` |
