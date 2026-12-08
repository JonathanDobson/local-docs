# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkerChannel

## GET /v1/Workspaces/{WorkspaceSid}/Workers/{WorkerSid}/Channels

operationId: `ListWorkerChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the WorkerChannels to read. |
| `WorkerSid` | path | string | yes | The SID of the Worker with the WorkerChannels to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Workspaces/{WorkspaceSid}/Workers/{WorkerSid}/Channels/{Sid}

operationId: `FetchWorkerChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the WorkerChannel to fetch. |
| `WorkerSid` | path | string | yes | The SID of the Worker with the WorkerChannel to fetch. |
| `Sid` | path | string | yes | The SID of the WorkerChannel to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker.worker_channel` |

## POST /v1/Workspaces/{WorkspaceSid}/Workers/{WorkerSid}/Channels/{Sid}

operationId: `UpdateWorkerChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the WorkerChannel to update. |
| `WorkerSid` | path | string | yes | The SID of the Worker with the WorkerChannel to update. |
| `Sid` | path | string | yes | The SID of the WorkerChannel to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Capacity` | integer |  | The total number of Tasks that the Worker should handle for the TaskChannel type. TaskRouter creates reservations for Tasks of this TaskChannel type up to the specified capacity. If the capacity is 0, no new reservations will be created. |
| `Available` | boolean |  | Whether the WorkerChannel is available. Set to `false` to prevent the Worker from receiving any new Tasks of this TaskChannel type. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker.worker_channel` |
