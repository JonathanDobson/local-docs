# Twilio - Numbers 1.0.0 — NumbersV2HostedNumberOrder

## GET /v2/HostedNumber/Orders/{Sid}

operationId: `FetchHostedNumberOrder`

Fetch a specific HostedNumberOrder.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this HostedNumberOrder. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.hosted_number_order` |

## POST /v2/HostedNumber/Orders/{Sid}

operationId: `UpdateHostedNumberOrder`

Updates a specific HostedNumberOrder.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the HostedNumberOrder resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `hosted_number_order_enum_status` | yes |  |
| `VerificationCallDelay` | integer |  | The number of seconds to wait before initiating the ownership verification call. Can be a value between 0 and 60, inclusive. |
| `VerificationCallExtension` | string |  | The numerical extension to dial when making the ownership verification call. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.hosted_number_order` |

## DELETE /v2/HostedNumber/Orders/{Sid}

operationId: `DeleteHostedNumberOrder`

Cancel the HostedNumberOrder (only available when the status is in `received`).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this HostedNumberOrder. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v2/HostedNumber/Orders

operationId: `ListHostedNumberOrder`

Retrieve a list of HostedNumberOrders belonging to the account initiating the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `hosted_number_order_enum_status` |  | The Status of this HostedNumberOrder. One of `received`, `pending-verification`, `verified`, `pending-loa`, `carrier-processing`, `testing`, `completed`, `failed`, or `action-required`. |
| `SmsCapability` | query | boolean |  | Whether the SMS capability will be hosted on our platform. Can be `true` of `false`. |
| `PhoneNumber` | query | string (phone-number) |  | An E164 formatted phone number hosted by this HostedNumberOrder. |
| `IncomingPhoneNumberSid` | query | string |  | A 34 character string that uniquely identifies the IncomingPhoneNumber resource created by this HostedNumberOrder. |
| `FriendlyName` | query | string |  | A human readable description of this resource, up to 128 characters. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/HostedNumber/Orders

operationId: `CreateHostedNumberOrder`

Host a phone number's capability on Twilio's platform.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumber` | string (phone-number) | yes | The number to host in [+E.164](https://en.wikipedia.org/wiki/E.164) format |
| `ContactPhoneNumber` | string (phone-number) | yes | The contact phone number of the person authorized to sign the Authorization Document. |
| `AddressSid` | string | yes | Optional. A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `Email` | string | yes | Optional. Email of the owner of this phone number that is being hosted. |
| `AccountSid` | string |  | This defaults to the AccountSid of the authorization the user is using. This can be provided to specify a subaccount to add the HostedNumberOrder to. |
| `FriendlyName` | string |  | A 128 character string that is a human readable text that describes this resource. |
| `CcEmails` | array of string |  | Optional. A list of emails that the LOA document for this HostedNumberOrder will be carbon copied to. |
| `SmsUrl` | string (uri) |  | The URL that Twilio should request when somebody sends an SMS to the phone number. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method that should be used to request the SmsUrl. Must be either `GET` or `POST`. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsFallbackUrl` | string (uri) |  | A URL that Twilio will request if an error occurs requesting or executing the TwiML defined by SmsUrl. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsCapability` | boolean |  | Used to specify that the SMS capability will be hosted on Twilio's platform. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that should be used to request the SmsFallbackUrl. Must be either `GET` or `POST`. This will be copied onto the IncomingPhoneNumber resource. |
| `StatusCallbackUrl` | string (uri) |  | Optional. The Status Callback URL attached to the IncomingPhoneNumber resource. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | Optional. The Status Callback Method attached to the IncomingPhoneNumber resource. |
| `SmsApplicationSid` | string |  | Optional. The 34 character sid of the application Twilio should use to handle SMS messages sent to this number. If a `SmsApplicationSid` is present, Twilio will ignore all of the SMS urls above and use those set on the application. |
| `ContactTitle` | string |  | The title of the person authorized to sign the Authorization Document for this phone number. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.hosted_number_order` |
