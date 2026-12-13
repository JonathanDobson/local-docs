# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskQueueBulkRealTimeStatistics

## POST /v1/Workspaces/{WorkspaceSid}/TaskQueues/RealTimeStatistics

operationId: `CreateTaskQueueBulkRealTimeStatistics`

Fetch a Task Queue Real Time Statistics in bulk for the array of TaskQueue SIDs, support upto 50 in a request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The unique SID identifier of the Workspace. |

Request body (application/json): object

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_queue.task_queue_bulk_real_time_statistics` |
