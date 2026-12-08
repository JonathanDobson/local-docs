# Twilio - Verify 1.0.0 — VerifyV2Service

## GET /v2/Services

operationId: `ListService`

Retrieve a list of all Verification Services for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services

operationId: `CreateService`

Create a new Verification Service.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the verification service. It can be up to 32 characters long. **This value should not contain PII.** |
| `CodeLength` | integer |  | The length of the verification code to generate. Must be an integer value between 4 and 10, inclusive. |
| `LookupEnabled` | boolean |  | Whether to perform a lookup with each verification started and return info about the phone number. |
| `SkipSmsToLandlines` | boolean |  | Whether to skip sending SMS verifications to landlines. Requires `lookup_enabled`. |
| `DtmfInputRequired` | boolean |  | Whether to ask the user to press a number before delivering the verify code in a phone call. |
| `TtsName` | string |  | The name of an alternative text-to-speech service to use in phone calls. Applies only to TTS languages. |
| `Psd2Enabled` | boolean |  | Whether to pass PSD2 transaction parameters when starting a verification. |
| `DoNotShareWarningEnabled` | boolean |  | Whether to add a security warning at the end of an SMS verification body. Disabled by default and applies only to SMS. Example SMS body: `Your AppName verification code is: 1234. Don’t share this code with anyone; our employees will never ask for the code` |
| `CustomCodeEnabled` | boolean |  | Whether to allow sending verifications with a custom code instead of a randomly generated one. |
| `Push.IncludeDate` | boolean |  | Optional configuration for the Push factors. If true, include the date in the Challenge's response. Otherwise, the date is omitted from the response. See [Challenge](https://www.twilio.com/docs/verify/api/challenge) resource’s details parameter for more info. Default: false. **Deprecated** do not use this parameter. This timestamp value is the same one as the one found in `date_created`, please use that one instead. |
| `Push.ApnCredentialSid` | string |  | Optional configuration for the Push factors. Set the APN Credential for this service. This will allow to send push notifications to iOS devices. See [Credential Resource](https://www.twilio.com/docs/notify/api/credential-resource) |
| `Push.FcmCredentialSid` | string |  | Optional configuration for the Push factors. Set the FCM Credential for this service. This will allow to send push notifications to Android devices. See [Credential Resource](https://www.twilio.com/docs/notify/api/credential-resource) |
| `Totp.Issuer` | string |  | Optional configuration for the TOTP factors. Set TOTP Issuer for this service. This will allow to configure the issuer of the TOTP URI. Defaults to the service friendly name if not provided. |
| `Totp.TimeStep` | integer |  | Optional configuration for the TOTP factors. Defines how often, in seconds, are TOTP codes generated. i.e, a new TOTP code is generated every time_step seconds. Must be between 20 and 60 seconds, inclusive. Defaults to 30 seconds |
| `Totp.CodeLength` | integer |  | Optional configuration for the TOTP factors. Number of digits for generated TOTP codes. Must be between 3 and 8, inclusive. Defaults to 6 |
| `Totp.Skew` | integer |  | Optional configuration for the TOTP factors. The number of time-steps, past and future, that are valid for validation of TOTP codes. Must be between 0 and 2, inclusive. Defaults to 1 |
| `DefaultTemplateSid` | string |  | The default message [template](https://www.twilio.com/docs/verify/api/templates). Will be used for all SMS verifications unless explicitly overriden. SMS channel only. |
| `Whatsapp.MsgServiceSid` | string |  | The SID of the Messaging Service containing WhatsApp Sender(s) that Verify will use to send WhatsApp messages to your users. |
| `Whatsapp.From` | string |  | The number to use as the WhatsApp Sender that Verify will use to send WhatsApp messages to your users.This WhatsApp Sender must be associated with a Messaging Service SID. |
| `Passkeys.RelyingParty.Id` | string |  | The Relying Party ID for Passkeys. This is the domain of your application, e.g. `example.com`. It is used to identify your application when creating Passkeys. |
| `Passkeys.RelyingParty.Name` | string |  | The Relying Party Name for Passkeys. This is the name of your application, e.g. `Example App`. It is used to identify your application when creating Passkeys. |
| `Passkeys.RelyingParty.Origins` | string |  | The Relying Party Origins for Passkeys. This is the origin of your application, e.g. `login.example.com,www.example.com`. It is used to identify your application when creating Passkeys, it can have multiple origins split by `,`. |
| `Passkeys.AuthenticatorAttachment` | string |  | The Authenticator Attachment for Passkeys. This is the type of authenticator that will be used to create Passkeys. It can be empty or it can have the values `platform`, `cross-platform` or `any`. |
| `Passkeys.DiscoverableCredentials` | string |  | Indicates whether credentials must be discoverable by the authenticator. It can be empty or it can have the values `required`, `preferred` or `discouraged`. |
| `Passkeys.UserVerification` | string |  | The User Verification for Passkeys. This is the type of user verification that will be used to create Passkeys. It can be empty or it can have the values `required`, `preferred` or `discouraged`. |
| `VerifyEventSubscriptionEnabled` | boolean |  | Whether to allow verifications from the service to reach the stream-events sinks if configured |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service` |

## GET /v2/Services/{Sid}

operationId: `FetchService`

Fetch specific Verification Service Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Verification Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service` |

## POST /v2/Services/{Sid}

operationId: `UpdateService`

Update a specific Verification Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the verification service. It can be up to 32 characters long. **This value should not contain PII.** |
| `CodeLength` | integer |  | The length of the verification code to generate. Must be an integer value between 4 and 10, inclusive. |
| `LookupEnabled` | boolean |  | Whether to perform a lookup with each verification started and return info about the phone number. |
| `SkipSmsToLandlines` | boolean |  | Whether to skip sending SMS verifications to landlines. Requires `lookup_enabled`. |
| `DtmfInputRequired` | boolean |  | Whether to ask the user to press a number before delivering the verify code in a phone call. |
| `TtsName` | string |  | The name of an alternative text-to-speech service to use in phone calls. Applies only to TTS languages. |
| `Psd2Enabled` | boolean |  | Whether to pass PSD2 transaction parameters when starting a verification. |
| `DoNotShareWarningEnabled` | boolean |  | Whether to add a privacy warning at the end of an SMS. **Disabled by default and applies only for SMS.** |
| `CustomCodeEnabled` | boolean |  | Whether to allow sending verifications with a custom code instead of a randomly generated one. |
| `Push.IncludeDate` | boolean |  | Optional configuration for the Push factors. If true, include the date in the Challenge's response. Otherwise, the date is omitted from the response. See [Challenge](https://www.twilio.com/docs/verify/api/challenge) resource’s details parameter for more info. Default: false. **Deprecated** do not use this parameter. |
| `Push.ApnCredentialSid` | string |  | Optional configuration for the Push factors. Set the APN Credential for this service. This will allow to send push notifications to iOS devices. See [Credential Resource](https://www.twilio.com/docs/notify/api/credential-resource) |
| `Push.FcmCredentialSid` | string |  | Optional configuration for the Push factors. Set the FCM Credential for this service. This will allow to send push notifications to Android devices. See [Credential Resource](https://www.twilio.com/docs/notify/api/credential-resource) |
| `Totp.Issuer` | string |  | Optional configuration for the TOTP factors. Set TOTP Issuer for this service. This will allow to configure the issuer of the TOTP URI. |
| `Totp.TimeStep` | integer |  | Optional configuration for the TOTP factors. Defines how often, in seconds, are TOTP codes generated. i.e, a new TOTP code is generated every time_step seconds. Must be between 20 and 60 seconds, inclusive. Defaults to 30 seconds |
| `Totp.CodeLength` | integer |  | Optional configuration for the TOTP factors. Number of digits for generated TOTP codes. Must be between 3 and 8, inclusive. Defaults to 6 |
| `Totp.Skew` | integer |  | Optional configuration for the TOTP factors. The number of time-steps, past and future, that are valid for validation of TOTP codes. Must be between 0 and 2, inclusive. Defaults to 1 |
| `DefaultTemplateSid` | string |  | The default message [template](https://www.twilio.com/docs/verify/api/templates). Will be used for all SMS verifications unless explicitly overriden. SMS channel only. |
| `Whatsapp.MsgServiceSid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/services) to associate with the Verification Service. |
| `Whatsapp.From` | string |  | The WhatsApp number to use as the sender of the verification messages. This number must be associated with the WhatsApp Message Service. |
| `Passkeys.RelyingParty.Id` | string |  | The Relying Party ID for Passkeys. This is the domain of your application, e.g. `example.com`. It is used to identify your application when creating Passkeys. |
| `Passkeys.RelyingParty.Name` | string |  | The Relying Party Name for Passkeys. This is the name of your application, e.g. `Example App`. It is used to identify your application when creating Passkeys. |
| `Passkeys.RelyingParty.Origins` | string |  | The Relying Party Origins for Passkeys. This is the origin of your application, e.g. `login.example.com,www.example.com`. It is used to identify your application when creating Passkeys, it can have multiple origins split by `,`. |
| `Passkeys.AuthenticatorAttachment` | string |  | The Authenticator Attachment for Passkeys. This is the type of authenticator that will be used to create Passkeys. It can be empty or it can have the values `platform`, `cross-platform` or `any`. |
| `Passkeys.DiscoverableCredentials` | string |  | Indicates whether credentials must be discoverable by the authenticator. It can be empty or it can have the values `required`, `preferred` or `discouraged`. |
| `Passkeys.UserVerification` | string |  | The User Verification for Passkeys. This is the type of user verification that will be used to create Passkeys. It can be empty or it can have the values `required`, `preferred` or `discouraged`. |
| `VerifyEventSubscriptionEnabled` | boolean |  | Whether to allow verifications from the service to reach the stream-events sinks if configured |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service` |

## DELETE /v2/Services/{Sid}

operationId: `DeleteService`

Delete a specific Verification Service Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Verification Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
