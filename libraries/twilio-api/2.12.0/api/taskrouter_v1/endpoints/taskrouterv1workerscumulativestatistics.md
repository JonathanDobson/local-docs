# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkersCumulativeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/Workers/CumulativeStatistics

operationId: `FetchWorkersCumulativeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the resource to fetch. |
| `EndDate` | query | string (date-time) |  | Only calculate statistics from this date and time and earlier, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `Minutes` | query | integer |  | Only calculate statistics since this many minutes in the past. The default 15 minutes. This is helpful for displaying statistics for the last 15 minutes, 240 minutes (4 hours), and 480 minutes (8 hours) to see trends. |
| `StartDate` | query | string (date-time) |  | Only calculate statistics from this date and time and later, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `TaskChannel` | query | string |  | Only calculate cumulative statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.worker.workers_cumulative_statistics` |
