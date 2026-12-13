# Twilio - Verify 1.0.0 — VerifyV2VerificationAttempt

## GET /v2/Attempts

operationId: `ListVerificationAttempt`

List all the verification attempts for a given Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DateCreatedAfter` | query | string (date-time) |  | Datetime filter used to consider only Verification Attempts created after this datetime on the summary aggregation. Given as GMT in ISO 8601 formatted datetime string: yyyy-MM-dd'T'HH:mm:ss'Z. |
| `DateCreatedBefore` | query | string (date-time) |  | Datetime filter used to consider only Verification Attempts created before this datetime on the summary aggregation. Given as GMT in ISO 8601 formatted datetime string: yyyy-MM-dd'T'HH:mm:ss'Z. |
| `ChannelData.To` | query | string |  | Destination of a verification. It is phone number in E.164 format. |
| `Country` | query | string (iso-country-code) |  | Filter used to query Verification Attempts sent to the specified destination country. |
| `Channel` | query | `verification_attempt_enum_channels` |  | Filter used to query Verification Attempts by communication channel. |
| `VerifyServiceSid` | query | string |  | Filter used to query Verification Attempts by verify service. Only attempts of the provided SID will be returned. |
| `VerificationSid` | query | string |  | Filter used to return all the Verification Attempts of a single verification. Only attempts of the provided verification SID will be returned. |
| `Status` | query | `verification_attempt_enum_conversion_status` |  | Filter used to query Verification Attempts by conversion status. Valid values are `UNCONVERTED`, for attempts that were not converted, and `CONVERTED`, for attempts that were confirmed. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Attempts/{Sid}

operationId: `FetchVerificationAttempt`

Fetch a specific verification attempt.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique SID identifier of a Verification Attempt |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.verification_attempt` |
