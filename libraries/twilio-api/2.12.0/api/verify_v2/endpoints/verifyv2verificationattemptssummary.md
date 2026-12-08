# Twilio - Verify 1.0.0 — VerifyV2VerificationAttemptsSummary

## GET /v2/Attempts/Summary

operationId: `FetchVerificationAttemptsSummary`

Get a summary of how many attempts were made and how many were converted.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `VerifyServiceSid` | query | string |  | Filter used to consider only Verification Attempts of the given verify service on the summary aggregation. |
| `DateCreatedAfter` | query | string (date-time) |  | Datetime filter used to consider only Verification Attempts created after this datetime on the summary aggregation. Given as GMT in ISO 8601 formatted datetime string: yyyy-MM-dd'T'HH:mm:ss'Z. |
| `DateCreatedBefore` | query | string (date-time) |  | Datetime filter used to consider only Verification Attempts created before this datetime on the summary aggregation. Given as GMT in ISO 8601 formatted datetime string: yyyy-MM-dd'T'HH:mm:ss'Z. |
| `Country` | query | string (iso-country-code) |  | Filter used to consider only Verification Attempts sent to the specified destination country on the summary aggregation. |
| `Channel` | query | `verification_attempts_summary_enum_channels` |  | Filter Verification Attempts considered on the summary aggregation by communication channel. |
| `DestinationPrefix` | query | string |  | Filter the Verification Attempts considered on the summary aggregation by Destination prefix. It is the prefix of a phone number in E.164 format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.verification_attempts_summary` |
