# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskQueueCumulativeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/TaskQueues/{TaskQueueSid}/CumulativeStatistics

operationId: `FetchTaskQueueCumulativeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueue to fetch. |
| `TaskQueueSid` | path | string | yes | The SID of the TaskQueue for which to fetch statistics. |
| `EndDate` | query | string (date-time) |  | Only calculate statistics from this date and time and earlier, specified in GMT as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time. |
| `Minutes` | query | integer |  | Only calculate statistics since this many minutes in the past. The default is 15 minutes. |
| `StartDate` | query | string (date-time) |  | Only calculate statistics from this date and time and later, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `TaskChannel` | query | string |  | Only calculate cumulative statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |
| `SplitByWaitTime` | query | string |  | A comma separated list of values that describes the thresholds, in seconds, to calculate statistics on. For each threshold specified, the number of Tasks canceled and reservations accepted above and below the specified thresholds in seconds are computed. TaskRouter will calculate statistics on up to 10,000 Tasks/Reservations for any given threshold. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task_queue.task_queue_cumulative_statistics` |
