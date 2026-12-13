# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkersStatistics

## GET /v1/Workspaces/{WorkspaceSid}/Workers/Statistics

operationId: `FetchWorkerStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Worker to fetch. |
| `Minutes` | query | integer |  | Only calculate statistics since this many minutes in the past. The default 15 minutes. This is helpful for displaying statistics for the last 15 minutes, 240 minutes (4 hours), and 480 minutes (8 hours) to see trends. |
| `StartDate` | query | string (date-time) |  | Only calculate statistics from this date and time and later, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `EndDate` | query | string (date-time) |  | Only calculate statistics from this date and time and earlier, specified in GMT as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time. |
| `TaskQueueSid` | query | string |  | The SID of the TaskQueue for which to fetch Worker statistics. |
| `TaskQueueName` | query | string |  | The `friendly_name` of the TaskQueue for which to fetch Worker statistics. |
| `FriendlyName` | query | string |  | Only include Workers with `friendly_name` values that match this parameter. |
| `TaskChannel` | query | string |  | Only calculate statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker.worker_statistics` |
