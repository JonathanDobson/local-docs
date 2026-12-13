# Twilio - Studio 1.0.0 — StudioV1EngagementContext

## GET /v1/Flows/{FlowSid}/Engagements/{EngagementSid}/Context

operationId: `FetchEngagementContext`

Retrieve the most recent context for an Engagement.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FlowSid` | path | string | yes | The SID of the Flow. |
| `EngagementSid` | path | string | yes | The SID of the Engagement. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow.engagement.engagement_context` |
