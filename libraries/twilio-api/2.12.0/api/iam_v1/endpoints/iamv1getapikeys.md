# Twilio - Iam 1.0.0 — IamV1GetApiKeys

## GET /v1/Keys

operationId: `ListGetKeys`

Retrieve a list of all Keys for a account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | query | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Payments resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
