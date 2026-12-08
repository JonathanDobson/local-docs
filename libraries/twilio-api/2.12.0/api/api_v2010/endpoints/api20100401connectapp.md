# Twilio - Api 1.0.0 — Api20100401ConnectApp

## GET /2010-04-01/Accounts/{AccountSid}/ConnectApps/{Sid}.json

operationId: `FetchConnectApp`

Fetch an instance of a connect-app

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ConnectApp resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the ConnectApp resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.connect_app` |

## POST /2010-04-01/Accounts/{AccountSid}/ConnectApps/{Sid}.json

operationId: `UpdateConnectApp`

Update a connect-app with the specified parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ConnectApp resources to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the ConnectApp resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AuthorizeRedirectUrl` | string (uri) |  | The URL to redirect the user to after we authenticate the user and obtain authorization to access the Connect App. |
| `CompanyName` | string |  | The company name to set for the Connect App. |
| `DeauthorizeCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method to use when calling `deauthorize_callback_url`. |
| `DeauthorizeCallbackUrl` | string (uri) |  | The URL to call using the `deauthorize_callback_method` to de-authorize the Connect App. |
| `Description` | string |  | A description of the Connect App. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `HomepageUrl` | string (uri) |  | A public URL where users can obtain more information about this Connect App. |
| `Permissions` | array of `connect_app_enum_permission` |  | A comma-separated list of the permissions you will request from the users of this ConnectApp. Can include: `get-all` and `post-all`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.connect_app` |

## DELETE /2010-04-01/Accounts/{AccountSid}/ConnectApps/{Sid}.json

operationId: `DeleteConnectApp`

Delete an instance of a connect-app

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ConnectApp resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the ConnectApp resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/ConnectApps.json

operationId: `ListConnectApp`

Retrieve a list of connect-apps belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ConnectApp resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
