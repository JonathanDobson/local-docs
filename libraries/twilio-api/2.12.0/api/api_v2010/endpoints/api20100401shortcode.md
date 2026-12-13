# Twilio - Api 1.0.0 — Api20100401ShortCode

## GET /2010-04-01/Accounts/{AccountSid}/SMS/ShortCodes/{Sid}.json

operationId: `FetchShortCode`

Fetch an instance of a short code

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ShortCode resource(s) to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the ShortCode resource to fetch |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.short_code` |

## POST /2010-04-01/Accounts/{AccountSid}/SMS/ShortCodes/{Sid}.json

operationId: `UpdateShortCode`

Update a short code with the following parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ShortCode resource(s) to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the ShortCode resource to update |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you created to describe this resource. It can be up to 64 characters long. By default, the `FriendlyName` is the short code. |
| `ApiVersion` | string |  | The API version to use to start a new TwiML session. Can be: `2010-04-01` or `2008-08-01`. |
| `SmsUrl` | string (uri) |  | The URL we should call when receiving an incoming SMS message to this short code. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use when calling the `sms_url`. Can be: `GET` or `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL that we should call if an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call the `sms_fallback_url`. Can be: `GET` or `POST`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.short_code` |

## GET /2010-04-01/Accounts/{AccountSid}/SMS/ShortCodes.json

operationId: `ListShortCode`

Retrieve a list of short-codes belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ShortCode resource(s) to read. |
| `FriendlyName` | query | string |  | The string that identifies the ShortCode resources to read. |
| `ShortCode` | query | string |  | Only show the ShortCode resources that match this pattern. You can specify partial numbers and use '*' as a wildcard for any digit. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
