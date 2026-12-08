# Twilio API definition for public-api voice 1.0.0 — schemas

## voice.v3.transcription.CreateRequestWithMediaUrl

| Field | Type | Required | Description |
|---|---|---|---|
| `transcriptionConfigurationId` | string | yes | The ID of the transcription configuration to use |
| `inputSource` | string enum: MEDIA_URL |  | Discriminator indicating the input source type |
| `mediaUrl` | string (uri) |  | URL to the media file to transcribe |
| `audioStartedAt` | string (date-time) |  | The start time of the audio recording |
| `participants` | array of `voice.v3.transcription.Participant` |  | Participants in the conversation. If omitted or partially specified, defaults from the transcription configuration will be applied. |

## voice.v3.transcription.CreateRequestWithSourceId

| Field | Type | Required | Description |
|---|---|---|---|
| `transcriptionConfigurationId` | string | yes | The ID of the transcription configuration to use |
| `inputSource` | string enum: SOURCE_ID |  | Discriminator indicating the input source type |
| `sourceId` | string | yes | The SID or TTID of the source audio to transcribe (e.g. a Twilio Recording SID). When provided, audioStartedAt is inferred from the recording's start time and does not need to be supplied by the caller. |
| `participants` | array of `voice.v3.transcription.Participant` |  | Array of participants in the conversation |

## voice.v3.transcription.LongRunningOperation202Response

Response envelope for long-running operations (202 Accepted pattern).
Returned immediately on acceptance and on each status poll. Extensible to allow
additional fields in future versions.

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string enum: PENDING, RUNNING, COMPLETED, FAILED | yes | Current status of the long-running operation. PENDING: accepted but not yet started. RUNNING: currently in progress. COMPLETED: successfully completed. FAILED: failed and cannot be completed. |
| `statusUrl` | string (uri) | yes | URI to poll for operation status. Mirrors the Location response header. Provided as a body field for programmatic access by JSON-parsing clients (RFC 9110 Section 15.3.3). |
| `transcription` | `voice.v3.transcription.Transcription` | yes |  |

## voice.v3.transcription.LongRunningOperationResponse

Status response for a transcription operation. Returns the current state of the
operation along with the full transcription resource. Poll this response to track
progress from acceptance through to completion or failure.

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string | yes | Unique identifier for the transcription operation. |
| `status` | string enum: PENDING, RUNNING, COMPLETED, FAILED | yes | Current status of the transcription operation. PENDING: accepted but not yet started. RUNNING: currently in progress. COMPLETED: successfully completed. FAILED: failed and cannot be completed. |
| `statusUrl` | string (uri) | yes | URL to poll for the latest operation status. |
| `transcription` | `voice.v3.transcription.Transcription` | yes |  |

## voice.v3.transcription.Participant

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: CUSTOMER, HUMAN_AGENT, AI_AGENT |  | The role of this participant in the conversation. |
| `address` | string |  | The phone number or identifier for this participant (E.164 format for phone numbers). Used to correlate this participant with their profile and conversation history. |
| `name` | string |  | User-defined name for this participant |
| `audioChannelIndex` | integer | yes | One-based index of the audio channel in a multi-channel recording |

## voice.v3.transcription.ResolvedConfiguration

| Field | Type | Required | Description |
|---|---|---|---|
| `transcriptionEngine` | string |  | The engine used for transcription (Deepgram, Google, or auto) |
| `speechModel` | string |  | The speech model used for transcription (e.g., nova-2, nova-3, chirp_2) |
| `language` | string |  | The language code for transcription |
| `transcriptionStatusCallback` | `voice.v3.transcription.TranscriptionStatusCallback` |  |  |
| `conversationConfigurationId` | string |  | Maestro conversation configuration ID |
| `participantDefaults` | array of object |  | Default participant configurations for the transcription |

## voice.v3.transcription.Transcription

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique identifier for a Transcription. This is also the transcriptionId returned in the LRO 202 response. |
| `accountId` | string | yes | Twilio Account SID |
| `status` | string enum: PENDING, RUNNING, COMPLETED, FAILED | yes | The current status of the transcription operation |
| `transcriptionConfigurationId` | string | yes | Unique identifier for a Transcription configuration. |
| `mediaUrl` | string (uri) |  | The third party media URL |
| `sourceId` | string |  | The source ID (recording ID) - used for tracking only |
| `audioStartedAt` | string (date-time) |  | The call/recording start time. When the transcription was created using a sourceId, this value is inferred from the recording resource's start time. When created using a mediaUrl, this reflects the value supplied by the caller. |
| `conversationId` | string |  | Maestro conversation ID, populated once the transcription has been stored in Maestro. |
| `participants` | array of `voice.v3.transcription.Participant` |  | Array of participants in the conversation |
| `duration` | integer |  | Audio duration in seconds |
| `resolvedConfiguration` | `voice.v3.transcription.ResolvedConfiguration` |  |  |
| `createdAt` | string (date-time) | yes | When this transcript was created |
| `updatedAt` | string (date-time) | yes | When this transcript was last updated |
| `url` | string (uri) | yes | The URL of this resource |
| `links` | object (uri-map) |  | Absolute URLs of resources related to this Transcription. Includes `conversation`, the Conversations API resource for this Transcription's `conversationId`, once the transcript has been stored. Omitted entirely when there is no related resource to link to. |

## voice.v3.transcription.TranscriptionList

| Field | Type | Required | Description |
|---|---|---|---|
| `transcriptions` | array of `voice.v3.transcription.Transcription` | yes | List of transcription resources |
| `meta` | object | yes |  |

## voice.v3.transcription.TranscriptionStatusCallback

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | The URL to call when transcription status changes |
| `method` | string enum: POST |  | The HTTP method to use for the callback, currently only POST is supported |
| `events` | array of string enum: COMPLETED |  | The transcription events that will trigger the callback |

