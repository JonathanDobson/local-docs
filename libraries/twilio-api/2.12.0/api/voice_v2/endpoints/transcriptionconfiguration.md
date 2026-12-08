# Twilio API definition for public-api voice 0.0.1 — TranscriptionConfiguration

## POST /v2/Configurations/Transcription

operationId: `CreateTranscriptionConfiguration`

Create a Transcription Configuration

Request body (application/json): `voice.v2.configuration.transcription.request`

| Response | Description | Body |
|---|---|---|
| 201 | Success | `voice.v2.configuration.transcription.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## GET /v2/Configurations/Transcription/{IdOrUniqueName}

operationId: `FetchTranscriptionConfiguration`

Get a Transcription Configuration by Id or UniqueName

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IdOrUniqueName` | path | string | yes | Config id or unique name |

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.transcription.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## PUT /v2/Configurations/Transcription/{IdOrUniqueName}

operationId: `UpdateTranscriptionConfiguration`

Update a Transcription Configuration by Id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IdOrUniqueName` | path | string | yes |  |

Request body (application/json): `voice.v2.configuration.transcription.request`

| Response | Description | Body |
|---|---|---|
| 200 | Success | `voice.v2.configuration.transcription.response` |
| 400 | Bad Input | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 401 | Unauthorized | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 404 | Not Found | `voice.v2.configuration.TwilioServiceErrorResponse` |
| 500 | Internal Server Error | `voice.v2.configuration.TwilioServiceErrorResponse` |

## DELETE /v2/Configurations/Transcription/{IdOrUniqueName}

operationId: `DeleteTranscriptionConfiguration`

Delete a Transcription Configuration by Id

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
