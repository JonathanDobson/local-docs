# Twilio - Insights 1.0.0 — InsightsV1Event

## GET /v1/Voice/{CallSid}/Events

operationId: `ListEvent`

Get a list of Call Insight Events for a Call.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CallSid` | path | string | yes | The unique SID identifier of the Call. |
| `Edge` | query | `event_enum_twilio_edge` |  | The Edge of this Event. One of `unknown_edge`, `carrier_edge`, `sip_edge`, `sdk_edge` or `client_edge`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
