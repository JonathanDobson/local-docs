# Twilio API definition for public-api voice 0.0.1 — RecordingConfiguration

## POST /v2/Configurations/Recording

operationId: `CreateRecordingConfiguration`

Create a Recording Configuration

Request body (application/json): `voice.v2.configuration.recording.request`

| Response | Description | Body |
|---|---|---|
| 201 | Success | `voice.v2.configuration.recording.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## GET /v2/Configurations/Recording/{IdOrUniqueName}

operationId: `FetchRecordingConfiguration`

Get a Recording Configuration by Id or UniqueName

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IdOrUniqueName` | path | string | yes | Config id or unique name |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.recording.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## PUT /v2/Configurations/Recording/{IdOrUniqueName}

operationId: `UpdateRecordingConfiguration`

Update a Recording Configuration by Id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IdOrUniqueName` | path | string | yes |  |

Request body (application/json): `voice.v2.configuration.recording.request`

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.recording.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## DELETE /v2/Configurations/Recording/{IdOrUniqueName}

operationId: `DeleteRecordingConfiguration`

Delete a Recording Configuration by Id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IdOrUniqueName` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |
