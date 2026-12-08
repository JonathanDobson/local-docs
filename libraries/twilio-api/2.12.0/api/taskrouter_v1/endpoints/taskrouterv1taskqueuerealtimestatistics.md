# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskQueueRealTimeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/TaskQueues/{TaskQueueSid}/RealTimeStatistics

operationId: `FetchTaskQueueRealTimeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to fetch. |
| `TaskQueueSid` | path | string | yes | The SID of the TaskQueue for which to fetch statistics. |
| `TaskChannel` | query | string |  | The TaskChannel for which to fetch statistics. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_queue.task_queue_real_time_statistics` |
