# Twilio - Api 1.0.0 — Api20100401Application

## GET /2010-04-01/Accounts/{AccountSid}/Applications.json

operationId: `ListApplication`

Retrieve a list of applications representing an application within the requesting account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Application resources to read. |
| `FriendlyName` | query | string |  | The string that identifies the Application resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/Applications.json

operationId: `CreateApplication`

Create a new application within your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ApiVersion` | string |  | The API version to use to start a new TwiML session. Can be: `2010-04-01` or `2008-08-01`. The default value is the account's default API version. |
| `VoiceUrl` | string (uri) |  | The URL we should call when the phone number assigned to this application receives a call. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url`. Can be: `GET` or `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `GET` or `POST`. |
| `VoiceCallerIdLookup` | boolean |  | Whether we should look up the caller's caller-ID name from the CNAM database (additional charges apply). Can be: `true` or `false`. |
| `SmsUrl` | string (uri) |  | The URL we should call when the phone number receives an incoming SMS message. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_url`. Can be: `GET` or `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `SmsStatusCallback` | string (uri) |  | The URL we should call using a POST method to send status information about SMS messages sent by the application. |
| `MessageStatusCallback` | string (uri) |  | The URL we should call using a POST method to send message status information to your application. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new application. It can be up to 64 characters long. |
| `PublicApplicationConnectEnabled` | boolean |  | Whether to allow other Twilio accounts to dial this applicaton using Dial verb. Can be: `true` or `false`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.application` |

## GET /2010-04-01/Accounts/{AccountSid}/Applications/{Sid}.json

operationId: `FetchApplication`

Fetch the application specified by the provided sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Application resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Application resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.application` |

## POST /2010-04-01/Accounts/{AccountSid}/Applications/{Sid}.json

operationId: `UpdateApplication`

Updates the application's properties

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Application resources to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Application resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `ApiVersion` | string |  | The API version to use to start a new TwiML session. Can be: `2010-04-01` or `2008-08-01`. The default value is your account's default API version. |
| `VoiceUrl` | string (uri) |  | The URL we should call when the phone number assigned to this application receives a call. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_url`. Can be: `GET` or `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `GET` or `POST`. |
| `VoiceCallerIdLookup` | boolean |  | Whether we should look up the caller's caller-ID name from the CNAM database (additional charges apply). Can be: `true` or `false`. |
| `SmsUrl` | string (uri) |  | The URL we should call when the phone number receives an incoming SMS message. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_url`. Can be: `GET` or `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `SmsStatusCallback` | string (uri) |  | Same as message_status_callback: The URL we should call using a POST method to send status information about SMS messages sent by the application. Deprecated, included for backwards compatibility. |
| `MessageStatusCallback` | string (uri) |  | The URL we should call using a POST method to send message status information to your application. |
| `PublicApplicationConnectEnabled` | boolean |  | Whether to allow other Twilio accounts to dial this applicaton using Dial verb. Can be: `true` or `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.application` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Applications/{Sid}.json

operationId: `DeleteApplication`

Delete the application by the specified application sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Application resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Application resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
