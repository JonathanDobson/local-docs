# Twilio - Verify 1.0.0 — VerifyV2Template

## GET /v2/Templates

operationId: `ListVerificationTemplate`

List all the available templates for a given Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FriendlyName` | query | string |  | String filter used to query templates with a given friendly name. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
