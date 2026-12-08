# Twilio - Supersim 1.0.0 — SupersimV1BillingPeriod

## GET /v1/Sims/{SimSid}/BillingPeriods

operationId: `ListBillingPeriod`

Retrieve a list of Billing Periods for a Super SIM.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SimSid` | path | string | yes | The SID of the Super SIM to list Billing Periods for. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
