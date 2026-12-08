# Twilio - Api 1.0.0 — Api20100401Account

## GET /2010-04-01/Accounts.json

operationId: `ListAccount`

Retrieves a collection of Accounts belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FriendlyName` | query | string |  | Only return the Account resources with friendly names that exactly match this name. |
| `Status` | query | `account_enum_status` |  | Only return Account resources with the given status. Can be `closed`, `suspended` or `active`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts.json

operationId: `CreateAccount`

Create a new Twilio Subaccount from the account making the request

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A human readable description of the account to create, defaults to `SubAccount Created at {YYYY-MM-DD HH:MM meridian}` |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account` |

## GET /2010-04-01/Accounts/{Sid}.json

operationId: `FetchAccount`

Fetch the account specified by the provided Account Sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Account Sid that uniquely identifies the account to fetch |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account` |

## POST /2010-04-01/Accounts/{Sid}.json

operationId: `UpdateAccount`

Modify the properties of a given Account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Account Sid that uniquely identifies the account to update |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | Update the human-readable description of this Account |
| `Status` | `account_enum_status` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account` |
| 409 | The account was modified by another request | object |
