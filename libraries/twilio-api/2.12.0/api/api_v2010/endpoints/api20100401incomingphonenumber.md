# Twilio - Api 1.0.0 — Api20100401IncomingPhoneNumber

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Sid}.json

operationId: `FetchIncomingPhoneNumber`

Fetch an incoming-phone-number belonging to the account used to make the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IncomingPhoneNumber resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IncomingPhoneNumber resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.incoming_phone_number` |

## POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Sid}.json

operationId: `UpdateIncomingPhoneNumber`

Update an incoming-phone-number instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IncomingPhoneNumber resource to update. For more information, see [Exchanging Numbers Between Subaccounts](https://www.twilio.com/docs/iam/api/subaccounts#exchanging-numbers). |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IncomingPhoneNumber resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AccountSid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IncomingPhoneNumber resource to update. For more information, see [Exchanging Numbers Between Subaccounts](https://www.twilio.com/docs/iam/api/subaccounts#exchanging-numbers). |
| `ApiVersion` | string |  | The API version to use for incoming calls made to the phone number. The default is `2010-04-01`. |
| `FriendlyName` | string |  | A descriptive string that you created to describe this phone number. It can be up to 64 characters long. By default, this is a formatted version of the phone number. |
| `SmsApplicationSid` | string |  | The SID of the application that should handle SMS messages sent to the number. If an `sms_application_sid` is present, we ignore all of the `sms_*_url` urls and use those set on the application. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `sms_fallback_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while requesting or executing the TwiML defined by `sms_url`. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `sms_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `SmsUrl` | string (uri) |  | The URL we should call when the phone number receives an incoming SMS message. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceApplicationSid` | string |  | The SID of the application we should use to handle phone calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use only those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `VoiceCallerIdLookup` | boolean |  | Whether to lookup the caller's name from the CNAM database and post it to your app. Can be: `true` or `false` and defaults to `false`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `voice_fallback_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `voice_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceUrl` | string (uri) |  | The URL that we should call to answer a call to the phone number. The `voice_url` will not be called if a `voice_application_sid` or a `trunk_sid` is set. |
| `EmergencyStatus` | `incoming_phone_number_enum_emergency_status` |  |  |
| `EmergencyAddressSid` | string |  | The SID of the emergency address configuration to use for emergency calling from this phone number. |
| `TrunkSid` | string |  | The SID of the Trunk we should use to handle phone calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use only those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `VoiceReceiveMode` | `incoming_phone_number_enum_voice_receive_mode` |  |  |
| `IdentitySid` | string |  | The SID of the Identity resource that we should associate with the phone number. Some regions require an identity to meet local regulations. |
| `AddressSid` | string |  | The SID of the Address resource we should associate with the phone number. Some regions require addresses to meet local regulations. |
| `BundleSid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.incoming_phone_number` |

## DELETE /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Sid}.json

operationId: `DeleteIncomingPhoneNumber`

Delete a phone-numbers belonging to the account used to make the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IncomingPhoneNumber resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the IncomingPhoneNumber resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers.json

operationId: `ListIncomingPhoneNumber`

Retrieve a list of incoming-phone-numbers belonging to the account used to make the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IncomingPhoneNumber resources to read. |
| `Beta` | query | boolean |  | Whether to include phone numbers new to the Twilio platform. Can be: `true` or `false` and the default is `true`. |
| `FriendlyName` | query | string |  | A string that identifies the IncomingPhoneNumber resources to read. |
| `PhoneNumber` | query | string (phone-number) |  | The phone numbers of the IncomingPhoneNumber resources to read. You can specify partial numbers and use '*' as a wildcard for any digit. |
| `Origin` | query | string |  | Whether to include phone numbers based on their origin. Can be: `twilio` or `hosted`. By default, phone numbers of all origin are included. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers.json

operationId: `CreateIncomingPhoneNumber`

Purchase a phone-number for the account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ApiVersion` | string |  | The API version to use for incoming calls made to the new phone number. The default is `2010-04-01`. |
| `FriendlyName` | string |  | A descriptive string that you created to describe the new phone number. It can be up to 64 characters long. By default, this is a formatted version of the new phone number. |
| `SmsApplicationSid` | string |  | The SID of the application that should handle SMS messages sent to the new phone number. If an `sms_application_sid` is present, we ignore all of the `sms_*_url` urls and use those set on the application. |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `sms_fallback_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `SmsFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs while requesting or executing the TwiML defined by `sms_url`. |
| `SmsMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `sms_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `SmsUrl` | string (uri) |  | The URL we should call when the new phone number receives an incoming SMS message. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceApplicationSid` | string |  | The SID of the application we should use to handle calls to the new phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use only those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `VoiceCallerIdLookup` | boolean |  | Whether to lookup the caller's name from the CNAM database and post it to your app. Can be: `true` or `false` and defaults to `false`. |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `voice_fallback_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceFallbackUrl` | string (uri) |  | The URL that we should call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `VoiceMethod` | string (http-method) enum: GET, POST |  | The HTTP method that we should use to call `voice_url`. Can be: `GET` or `POST` and defaults to `POST`. |
| `VoiceUrl` | string (uri) |  | The URL that we should call to answer a call to the new phone number. The `voice_url` will not be called if a `voice_application_sid` or a `trunk_sid` is set. |
| `EmergencyStatus` | `incoming_phone_number_enum_emergency_status` |  |  |
| `EmergencyAddressSid` | string |  | The SID of the emergency address configuration to use for emergency calling from the new phone number. |
| `TrunkSid` | string |  | The SID of the Trunk we should use to handle calls to the new phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use only those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `IdentitySid` | string |  | The SID of the Identity resource that we should associate with the new phone number. Some regions require an identity to meet local regulations. |
| `AddressSid` | string |  | The SID of the Address resource we should associate with the new phone number. Some regions require addresses to meet local regulations. |
| `VoiceReceiveMode` | `incoming_phone_number_enum_voice_receive_mode` |  |  |
| `BundleSid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |
| `PhoneNumber` | string (phone-number) |  | The phone number to purchase specified in [E.164](https://www.twilio.com/docs/glossary/what-e164) format. E.164 phone numbers consist of a + followed by the country code and subscriber number without punctuation characters. For example, +14155551234. |
| `AreaCode` | string |  | The desired area code for your new incoming phone number. Can be any three-digit, US or Canada area code. We will provision an available phone number within this area code for you. **You must provide an `area_code` or a `phone_number`.** (US and Canada only). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.incoming_phone_number` |
