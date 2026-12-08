# Twilio - Api 1.0.0 — Api20100401SigningKey

## GET /2010-04-01/Accounts/{AccountSid}/SigningKeys.json

operationId: `ListSigningKey`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /2010-04-01/Accounts/{AccountSid}/SigningKeys/{Sid}.json

operationId: `FetchSigningKey`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.signing_key` |

## POST /2010-04-01/Accounts/{AccountSid}/SigningKeys/{Sid}.json

operationId: `UpdateSigningKey`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.signing_key` |

## DELETE /2010-04-01/Accounts/{AccountSid}/SigningKeys/{Sid}.json

operationId: `DeleteSigningKey`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
