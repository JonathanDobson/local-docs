# Twilio - Insights 1.0.0 — InsightsV1CallSummary

## GET /v1/Voice/{CallSid}/Summary

operationId: `FetchSummary`

Get a specific Call Summary.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CallSid` | path | string | yes | The unique SID identifier of the Call. |
| `ProcessingState` | query | `summary_enum_processing_state` |  | The Processing State of this Call Summary. One of `complete`, `partial` or `all`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.call.summary` |
