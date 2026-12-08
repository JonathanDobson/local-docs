# Twilio - Taskrouter 1.0.0 — TaskrouterV1WorkflowRealTimeStatistics

## GET /v1/Workspaces/{WorkspaceSid}/Workflows/{WorkflowSid}/RealTimeStatistics

operationId: `FetchWorkflowRealTimeStatistics`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Workflow to fetch. |
| `WorkflowSid` | path | string | yes | Returns the list of Tasks that are being controlled by the Workflow with the specified SID value. |
| `TaskChannel` | query | string |  | Only calculate real-time statistics on this TaskChannel. Can be the TaskChannel's SID or its `unique_name`, such as `voice`, `sms`, or `default`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.workflow.workflow_real_time_statistics` |
