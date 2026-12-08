# Twilio - Studio 1.0.0 — StudioV2ExecutionContext

## GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Context

operationId: `FetchExecutionContext`

Retrieve the most recent context for an Execution.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Execution context to fetch. |
| `ExecutionSid` | path | string | yes | The SID of the Execution context to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.execution.execution_context` |
