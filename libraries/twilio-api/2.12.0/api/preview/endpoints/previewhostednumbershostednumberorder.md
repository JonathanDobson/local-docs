# Twilio - Preview 1.0.0 — PreviewHostedNumbersHostedNumberOrder

## GET /HostedNumbers/HostedNumberOrders/{Sid}

operationId: `FetchHostedNumbersHostedNumberOrder`

Fetch a specific HostedNumberOrder.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this HostedNumberOrder. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.hosted_numbers.hosted_number_order` |

## POST /HostedNumbers/HostedNumberOrders/{Sid}

operationId: `UpdateHostedNumbersHostedNumberOrder`

Updates a specific HostedNumberOrder.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this HostedNumberOrder. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A 64 character string that is a human readable text that describes this resource. |
| `UniqueName` | string |  | Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `Email` | string |  | Email of the owner of this phone number that is being hosted. |
| `CcEmails` | array of string |  | Optional. A list of emails that LOA document for this HostedNumberOrder will be carbon copied to. |
| `Status` | `hosted_number_order_enum_status` |  |  |
| `VerificationCode` | string |  | A verification code that is given to the user via a phone call to the phone number that is being hosted. |
| `VerificationType` | `hosted_number_order_enum_verification_type` |  |  |
| `VerificationDocumentSid` | string |  | Optional. The unique sid identifier of the Identity Document that represents the document for verifying ownership of the number to be hosted. Required when VerificationType is phone-bill. |
| `Extension` | string |  | Digits to dial after connecting the verification call. |
| `CallDelay` | integer |  | The number of seconds, between 0 and 60, to delay before initiating the verification call. Defaults to 0. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.hosted_numbers.hosted_number_order` |

## DELETE /HostedNumbers/HostedNumberOrders/{Sid}

operationId: `DeleteHostedNumbersHostedNumberOrder`

Cancel the HostedNumberOrder (only available when the status is in `received`).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this HostedNumberOrder. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /HostedNumbers/HostedNumberOrders

operationId: `ListHostedNumbersHostedNumberOrder`

Retrieve a list of HostedNumberOrders belonging to the account initiating the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `hosted_number_order_enum_status` |  | The Status of this HostedNumberOrder. One of `received`, `pending-verification`, `verified`, `pending-loa`, `carrier-processing`, `testing`, `completed`, `failed`, or `action-required`. |
| `PhoneNumber` | query | string (phone-number) |  | An E164 formatted phone number hosted by this HostedNumberOrder. |
| `IncomingPhoneNumberSid` | query | string |  | A 34 character string that uniquely identifies the IncomingPhoneNumber resource created by this HostedNumberOrder. |
| `FriendlyName` | query | string |  | A human readable description of this resource, up to 64 characters. |
| `UniqueName` | query | string |  | Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /HostedNumbers/HostedNumberOrders

operationId: `CreateHostedNumbersHostedNumberOrder`

Host a phone number's capability on Twilio's platform.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumber` | string (phone-number) | yes | The number to host in [+E.164](https://en.wikipedia.org/wiki/E.164) format |
| `SmsCapability` | boolean | yes | Used to specify that the SMS capability will be hosted on Twilio's platform. |
| `AccountSid` | string |  | This defaults to the AccountSid of the authorization the user is using. This can be provided to specify a subaccount to add the HostedNumberOrder to. |
| `FriendlyName` | string |  | A 64 character string that is a human readable text that describes this resource. |
| `UniqueName` | string |  | Optional. Provides a unique and addressable name to be assigned to this HostedNumberOrder, assigned by the developer, to be optionally used in addition to SID. |
| `CcEmails` | array of string |  | Optional. A list of emails that the LOA document for this HostedNumberOrder will be carbon copied to. |
| `SmsUrl` | string (uri) |  | The URL that Twilio should request when somebody sends an SMS to the phone number. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method that should be used to request the SmsUrl. Must be either `GET` or `POST`. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsFallbackUrl` | string (uri) |  | A URL that Twilio will request if an error occurs requesting or executing the TwiML defined by SmsUrl. This will be copied onto the IncomingPhoneNumber resource. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that should be used to request the SmsFallbackUrl. Must be either `GET` or `POST`. This will be copied onto the IncomingPhoneNumber resource. |
| `StatusCallbackUrl` | string (uri) |  | Optional. The Status Callback URL attached to the IncomingPhoneNumber resource. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | Optional. The Status Callback Method attached to the IncomingPhoneNumber resource. |
| `SmsApplicationSid` | string |  | Optional. The 34 character sid of the application Twilio should use to handle SMS messages sent to this number. If a `SmsApplicationSid` is present, Twilio will ignore all of the SMS urls above and use those set on the application. |
| `AddressSid` | string |  | Optional. A 34 character string that uniquely identifies the Address resource that represents the address of the owner of this phone number. |
| `Email` | string |  | Optional. Email of the owner of this phone number that is being hosted. |
| `VerificationType` | `hosted_number_order_enum_verification_type` |  |  |
| `VerificationDocumentSid` | string |  | Optional. The unique sid identifier of the Identity Document that represents the document for verifying ownership of the number to be hosted. Required when VerificationType is phone-bill. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `preview.hosted_numbers.hosted_number_order` |
