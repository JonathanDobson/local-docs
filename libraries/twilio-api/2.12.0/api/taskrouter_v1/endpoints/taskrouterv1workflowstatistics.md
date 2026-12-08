# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkflowStatistics

## GET /v1/Workspaces/{WorkspaceSid}/Workflows/{WorkflowSid}/Statistics

operationId: `FetchWorkflowStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to fetch. |
| `WorkflowSid` | path | string | yes | Returns the list of Tasks that are being controlled by the Workflow with the specified SID value. |
| `Minutes` | query | integer |  | Only calculate statistics since this many minutes in the past. The default 15 minutes. This is helpful for displaying statistics for the last 15 minutes, 240 minutes (4 hours), and 480 minutes (8 hours) to see trends. |
| `StartDate` | query | string (date-time) |  | Only calculate statistics from this date and time and later, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `EndDate` | query | string (date-time) |  | Only calculate statistics from this date and time and earlier, specified in GMT as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time. |
| `TaskChannel` | query | string |  | Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |
| `SplitByWaitTime` | query | string |  | A comma separated list of values that describes the thresholds, in seconds, to calculate statistics on. For each threshold specified, the number of Tasks canceled and reservations accepted above and below the specified thresholds in seconds are computed. For example, `5,30` would show splits of Tasks that were canceled or accepted before and after 5 seconds and before and after 30 seconds. This can be used to show short abandoned Tasks or Tasks that failed to meet an SLA. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.workflow.workflow_statistics` |
