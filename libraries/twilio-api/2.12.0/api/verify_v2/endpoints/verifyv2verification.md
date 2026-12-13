# Twilio - Verify 1.0.0 — VerifyV2Verification

## POST /v2/Services/{ServiceSid}/Verifications

operationId: `CreateVerification`

Create a new Verification using a Service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the verification [Service](https://www.twilio.com/docs/verify/api/service) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `To` | string | yes | The phone number or [email](https://www.twilio.com/docs/verify/email) to verify. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |
| `Channel` | string | yes | The verification method to use. One of: [`email`](https://www.twilio.com/docs/verify/email), `sms`, `whatsapp`, `call`, `sna` or `auto`. |
| `CustomFriendlyName` | string |  | A custom user defined friendly name that overwrites the existing one in the verification message |
| `CustomMessage` | string |  | The text of a custom message to use for the verification [DEPRECATED]. |
| `SendDigits` | string |  | The digits to send after a phone call is answered, for example, to dial an extension. For more information, see the Programmable Voice documentation of [sendDigits](https://www.twilio.com/docs/voice/twiml/number#attributes-sendDigits). |
| `Locale` | string |  | Locale will automatically resolve based on phone number country code for SMS, WhatsApp, and call channel verifications. It will fallback to English or the template’s default translation if the selected translation is not available. This parameter will override the automatic locale resolution. [See supported languages and more information here](https://www.twilio.com/docs/verify/supported-languages). |
| `CustomCode` | string |  | A pre-generated code to use for verification. The code can be between 4 and 10 characters, inclusive. |
| `Amount` | string |  | The amount of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `Payee` | string |  | The payee of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `RateLimits` | object |  | The custom key-value pairs of Programmable Rate Limits. Keys correspond to `unique_name` fields defined when [creating your Rate Limit](https://www.twilio.com/docs/verify/api/service-rate-limits). Associated value pairs represent values in the request that you are rate limiting on. You may include multiple Rate Limit values in each request. |
| `ChannelConfiguration` | object |  | [`email`](https://www.twilio.com/docs/verify/email) channel configuration in json format. The fields 'from' and 'from_name' are optional but if included the 'from' field must have a valid email address. |
| `AppHash` | string |  | Your [App Hash](https://developers.google.com/identity/sms-retriever/verify#computing_your_apps_hash_string) to be appended at the end of your verification SMS body. Applies only to SMS. Example SMS body: `<#> Your AppName verification code is: 1234 He42w354ol9`. |
| `TemplateSid` | string |  | The message [template](https://www.twilio.com/docs/verify/api/templates). If provided, will override the default template for the Service. SMS and Voice channels only. If the `Templates` parameter is also provided, `Templates` takes precedence over this parameter. |
| `TemplateCustomSubstitutions` | string |  | A stringified JSON object in which the keys are the template's special variables and the values are the variables substitutions. |
| `Templates` | string |  | A stringified JSON array of template entries, ordered by preference. Each entry is an object with the following fields: `sid` (string, required, matching `^HJ[0-9a-fA-F]{32}$`) — the SID of the message [template](https://www.twilio.com/docs/verify/api/templates) to apply; and `substitutions` (object, optional) — a key-value map in which the keys are the template's special variables and the values are their substitution values. The array may contain up to 10 entries. If provided, `Templates` takes precedence over `TemplateSid` and `TemplateCustomSubstitutions`. |
| `DeviceIp` | string |  | Strongly encouraged if using the auto channel. The IP address of the client's device. If provided, it has to be a valid IPv4 or IPv6 address. |
| `EnableSnaClientToken` | boolean |  | An optional Boolean value to indicate the requirement of sna client token in the SNA URL invocation response for added security. This token must match in the Verification Check request to confirm phone number verification. |
| `RiskCheck` | `verification_enum_risk_check` |  |  |
| `Tags` | string |  | A string containing a JSON map of key value pairs of tags to be recorded as metadata for the message. The tags will also be included as part of the verification and message status event type payloads. The object may contain up to 10 tags. Keys and values can each be up to 128 characters in length. **This value should not contain PII.** |
| `Risk.TelemetryId` | string |  | The device telemetry identifier produced by the Twilio device fingerprinting SDK for the session requesting the verification. When provided, Verify requests a device risk evaluation before sending the verification and returns its outcome in `risk_response`. Each value can be evaluated only once, so a new one is required for every request, including resends; a reused value is blocked. **This value should not contain PII.** |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.verification` |
| 403 | Forbidden | object |
| 429 | Too Many Requests | object |

## GET /v2/Services/{ServiceSid}/Verifications/{Sid}

operationId: `FetchVerification`

Fetch a specific Verification

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the verification [Service](https://www.twilio.com/docs/verify/api/service) to fetch the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Verification resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.verification` |

## POST /v2/Services/{ServiceSid}/Verifications/{Sid}

operationId: `UpdateVerification`

Update a Verification status

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the verification [Service](https://www.twilio.com/docs/verify/api/service) to update the resource from. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Verification resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `verification_enum_status` | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.verification` |
