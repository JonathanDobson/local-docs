# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkersRealTimeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/Workers/RealTimeStatistics

operationId: `FetchWorkersRealTimeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the resource to fetch. |
| `TaskChannel` | query | string |  | Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker.workers_real_time_statistics` |
