# Sample/reference Twilio API. 1.0.0 — InsightsV1GetOutboundPhoneNumbersReport

## GET /v2/Voice/Reports/PhoneNumbers/Outbound/{reportId}

operationId: `ListOutboundPhoneNumbersReport`

List Outbound Phone Numbers Level Reports

Get Outbound Phone Numbers Level Report for the given Report Id.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `reportId` | path | string | yes | A unique Report Id. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
