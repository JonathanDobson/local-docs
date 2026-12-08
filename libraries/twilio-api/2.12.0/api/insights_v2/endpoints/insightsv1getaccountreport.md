# Sample/reference Twilio API. 1.0.0 — InsightsV1GetAccountReport

## GET /v2/Voice/Reports/{reportId}

operationId: `FetchAccountReport`

Fetch Voice Insights Account Level Report

Get Account Level Report for the given Report Id.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `reportId` | path | string | yes | A unique request id. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v2.account_report` |
