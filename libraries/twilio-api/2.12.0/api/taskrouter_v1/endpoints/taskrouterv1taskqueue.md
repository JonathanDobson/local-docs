# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskQueue

## GET /v1/Workspaces/{WorkspaceSid}/TaskQueues/{Sid}

operationId: `FetchTaskQueue`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to fetch. |
| `Sid` | path | string | yes | The SID of the TaskQueue resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_queue` |

## POST /v1/Workspaces/{WorkspaceSid}/TaskQueues/{Sid}

operationId: `UpdateTaskQueue`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to update. |
| `Sid` | path | string | yes | The SID of the TaskQueue resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the TaskQueue. For example `Support-Tier 1`, `Sales`, or `Escalation`. |
| `TargetWorkers` | string |  | A string describing the Worker selection criteria for any Tasks that enter the TaskQueue. For example '"language" == "spanish"' If no TargetWorkers parameter is provided, Tasks will wait in the queue until they are either deleted or moved to another queue. Additional examples on how to describing Worker selection criteria below. |
| `ReservationActivitySid` | string |  | The SID of the Activity to assign Workers when a task is reserved for them. |
| `AssignmentActivitySid` | string |  | The SID of the Activity to assign Workers when a task is assigned for them. |
| `MaxReservedWorkers` | integer |  | The maximum number of Workers to create reservations for the assignment of a task while in the queue. Maximum of 50. |
| `TaskOrder` | `task_queue_enum_task_order` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_queue` |

## DELETE /v1/Workspaces/{WorkspaceSid}/TaskQueues/{Sid}

operationId: `DeleteTaskQueue`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to delete. |
| `Sid` | path | string | yes | The SID of the TaskQueue resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Workspaces/{WorkspaceSid}/TaskQueues

operationId: `ListTaskQueue`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to read. |
| `FriendlyName` | query | string |  | The `friendly_name` of the TaskQueue resources to read. |
| `EvaluateWorkerAttributes` | query | string |  | The attributes of the Workers to read. Returns the TaskQueues with Workers that match the attributes specified in this parameter. |
| `WorkerSid` | query | string |  | The SID of the Worker with the TaskQueue resources to read. |
| `Ordering` | query | string |  | Sorting parameter for TaskQueues |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Workspaces/{WorkspaceSid}/TaskQueues

operationId: `CreateTaskQueue`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace that the new TaskQueue belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the TaskQueue. For example `Support-Tier 1`, `Sales`, or `Escalation`. |
| `TargetWorkers` | string |  | A string that describes the Worker selection criteria for any Tasks that enter the TaskQueue. For example, `'"language" == "spanish"'`. The default value is `1==1`. If this value is empty, Tasks will wait in the TaskQueue until they are deleted or moved to another TaskQueue. For more information about Worker selection, see [Describing Worker selection criteria](https://www.twilio.com/docs/taskrouter/api/taskqueues#target-workers). |
| `MaxReservedWorkers` | integer |  | The maximum number of Workers to reserve for the assignment of a Task in the queue. Can be an integer between 1 and 50, inclusive and defaults to 1. |
| `TaskOrder` | `task_queue_enum_task_order` |  |  |
| `ReservationActivitySid` | string |  | The SID of the Activity to assign Workers when a task is reserved for them. |
| `AssignmentActivitySid` | string |  | The SID of the Activity to assign Workers when a task is assigned to them. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `taskrouter.v1.workspace.task_queue` |
