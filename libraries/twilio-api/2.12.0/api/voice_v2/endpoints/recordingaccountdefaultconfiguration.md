# Twilio API definition for public-api voice 0.0.1 — RecordingAccountDefaultConfiguration

## GET /v2/AccountDefaultConfiguration/Recording

operationId: `FetchAccountDefaultRecordingConfiguration`

Get the Account Default Recording Configuration

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.account_default_configuration.recording.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## POST /v2/AccountDefaultConfiguration/Recording

operationId: `CreateAccountDefaultRecordingConfiguration`

Create an Account Default Recording Configuration

Request body (application/json): `voice.v2.account_default_configuration.recording.request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v2.account_default_configuration.recording.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 409 | Conflict - Account Default Configuration already exists | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 422 | Unprocessable Entity | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## PUT /v2/AccountDefaultConfiguration/Recording

operationId: `UpdateAccountDefaultRecordingConfiguration`

Update the Account Default Recording Configuration

Request body (application/json): `voice.v2.account_default_configuration.recording.request`

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.account_default_configuration.recording.response` |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 412 | Precondition Failed - ETag mismatch | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |

## DELETE /v2/AccountDefaultConfiguration/Recording

operationId: `DeleteAccountDefaultRecordingConfiguration`

Delete the Account Default Recording Configuration

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Input | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.account_default_configuration.TwilioServiceErrorResponse` |
