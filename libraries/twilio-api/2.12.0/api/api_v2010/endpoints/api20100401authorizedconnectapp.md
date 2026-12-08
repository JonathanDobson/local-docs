# Twilio - Api 1.0.0 — Api20100401AuthorizedConnectApp

## GET /2010-04-01/Accounts/{AccountSid}/AuthorizedConnectApps/{ConnectAppSid}.json

operationId: `FetchAuthorizedConnectApp`

Fetch an instance of an authorized-connect-app

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AuthorizedConnectApp resource to fetch. |
| `ConnectAppSid` | path | string | yes | The SID of the Connect App to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.authorized_connect_app` |

## GET /2010-04-01/Accounts/{AccountSid}/AuthorizedConnectApps.json

operationId: `ListAuthorizedConnectApp`

Retrieve a list of authorized-connect-apps belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AuthorizedConnectApp resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
