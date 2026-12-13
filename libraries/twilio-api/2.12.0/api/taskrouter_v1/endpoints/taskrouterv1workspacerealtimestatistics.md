# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkspaceRealTimeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/RealTimeStatistics

operationId: `FetchWorkspaceRealTimeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace to fetch. |
| `TaskChannel` | query | string |  | Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.workspace_real_time_statistics` |
