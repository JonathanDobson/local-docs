# Twilio - Accounts 1.0.0 — AccountsV1ComplianceSignalsCheck

## POST /v1/ComplianceSignals/Check

operationId: `CreateComplianceSignalsCheck`

Evaluate compliance signals for a message

Evaluates compliance signals for a message to a phone number. Only the `QUIET_HOURS` signal is supported for now. The request and the response are JSON. The errors returned by the service are RFC 9457 problem details; errors raised before the request reaches the service, such as authentication failures, use the standard Twilio error format.

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `signals` | array of string | yes | The signals to evaluate. Only `QUIET_HOURS` is supported. |
| `to` | string | yes | The recipient phone number in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |
| `body` | string |  | The content of the message, at most 1600 characters. Required if `useCase` is not provided. |
| `useCase` | string |  | The intent of the message, one of `OTP`, `NOTIFICATIONS`, `FRAUD`, `SECURITY`, `CUSTOMERCARE`, `DELIVERY`, `EDUCATION`, `EVENTS`, `POLLING`, `ANNOUNCEMENTS` or `MARKETING`. Required if `body` is not provided. It is used instead of the body when both are given. |
| `channel` | string |  | The channel the message is sent on, one of `SMS`, `MMS`, `RCS` or `CALL`. Defaults to `SMS`. |
| `countryIsoCode` | string | yes | The ISO 3166-1 alpha-2 country of the recipient. Only `US` is supported. |
| `zipCode` | string |  | The US zip code of the recipient, 5 digits or ZIP+4. When it is not given or not known, the location is inferred from the phone number. |
| `sendAt` | string |  | An [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) timestamp, in UTC or with an offset, to evaluate a scheduled delivery instead of the current time. It must not be in the past. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.compliance_signals_check` |
| 400 | Invalid request. The detail lists the failed checks, for example `INVALID_SIGNALS`, `INVALID_TO_NUMBER`, `BODY_OR_USE_CASE_REQUIRED`, `BODY_TOO_LONG`, `INVALID_USE_CASE`, `INVALID_CHANNEL`, `COUNTRY_ISO_CODE_REQUIRED`, `INVALID_DESTINATION_COUNTRY`, `INVALID_ZIP_CODE` or `INVALID_SEND_AT`. | `accounts.v1.compliance_signals_check_problem` |
| 415 | Unsupported media type. The Content-Type header is not application/json. | `accounts.v1.compliance_signals_check_problem` |
| 429 | Too many requests. | `accounts.v1.compliance_signals_check_problem` |
| 500 | Internal server error. | `accounts.v1.compliance_signals_check_problem` |
