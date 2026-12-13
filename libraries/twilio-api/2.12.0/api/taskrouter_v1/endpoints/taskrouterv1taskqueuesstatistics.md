# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskQueuesStatistics

## GET /v1/Workspaces/{WorkspaceSid}/TaskQueues/Statistics

operationId: `ListTaskQueuesStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskQueues to read. |
| `EndDate` | query | string (date-time) |  | Only calculate statistics from this date and time and earlier, specified in GMT as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time. |
| `FriendlyName` | query | string |  | The `friendly_name` of the TaskQueue statistics to read. |
| `Minutes` | query | integer |  | Only calculate statistics since this many minutes in the past. The default is 15 minutes. |
| `StartDate` | query | string (date-time) |  | Only calculate statistics from this date and time and later, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `TaskChannel` | query | string |  | Only calculate statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |
| `SplitByWaitTime` | query | string |  | A comma separated list of values that describes the thresholds, in seconds, to calculate statistics on. For each threshold specified, the number of Tasks canceled and reservations accepted above and below the specified thresholds in seconds are computed. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
