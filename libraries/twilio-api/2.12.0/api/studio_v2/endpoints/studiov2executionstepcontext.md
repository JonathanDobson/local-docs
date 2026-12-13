# Twilio - Studio 1.0.0 — StudioV2ExecutionStepContext

## GET /v2/Flows/{FlowSid}/Executions/{ExecutionSid}/Steps/{StepSid}/Context

operationId: `FetchExecutionStepContext`

Retrieve the context for an Execution Step.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Step to fetch. |
| `ExecutionSid` | path | string | yes | The SID of the Execution resource with the Step to fetch. |
| `StepSid` | path | string | yes | The SID of the Step to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow.execution.execution_step.execution_step_context` |
