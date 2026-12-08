# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskChannel

## GET /v1/Workspaces/{WorkspaceSid}/TaskChannels/{Sid}

operationId: `FetchTaskChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Task Channel to fetch. |
| `Sid` | path | string | yes | The SID of the Task Channel resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_channel` |

## POST /v1/Workspaces/{WorkspaceSid}/TaskChannels/{Sid}

operationId: `UpdateTaskChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Task Channel to update. |
| `Sid` | path | string | yes | The SID of the Task Channel resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the Task Channel. It can be up to 64 characters long. |
| `ChannelOptimizedRouting` | boolean |  | Whether the TaskChannel should prioritize Workers that have been idle. If `true`, Workers that have been idle the longest are prioritized. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_channel` |

## DELETE /v1/Workspaces/{WorkspaceSid}/TaskChannels/{Sid}

operationId: `DeleteTaskChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Task Channel to delete. |
| `Sid` | path | string | yes | The SID of the Task Channel resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Workspaces/{WorkspaceSid}/TaskChannels

operationId: `ListTaskChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Task Channel to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Workspaces/{WorkspaceSid}/TaskChannels

operationId: `CreateTaskChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace that the new Task Channel belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Task Channel. It can be up to 64 characters long. |
| `UniqueName` | string | yes | An application-defined string that uniquely identifies the Task Channel, such as `voice` or `sms`. |
| `ChannelOptimizedRouting` | boolean |  | Whether the Task Channel should prioritize Workers that have been idle. If `true`, Workers that have been idle the longest are prioritized. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `taskrouter.v1.workspace.task_channel` |
