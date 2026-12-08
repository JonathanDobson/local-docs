# Twilio - Studio 1.0.0 — StudioV1StepContext

## GET /v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Steps/{StepSid}/Context

operationId: `FetchStepContext`

Retrieve the context for an Engagement Step.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow with the Step to fetch. |
| `EngagementSid` | path | string | yes | The SID of the Engagement with the Step to fetch. |
| `StepSid` | path | string | yes | The SID of the Step to fetch |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow.engagement.step.step_context` |
