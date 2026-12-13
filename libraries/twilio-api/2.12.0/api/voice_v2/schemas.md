# Twilio API definition for public-api voice 0.0.1 — schemas

## VoiceErrorCode

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int64) | yes |  |

## account_sid

Type: string

## bundle_sid

Type: string

## pn_did

Type: string

## pn_sid

Type: string

## pn_sid_or_did

Type: string

## regulation_sid

Type: string

## voice.v2.account_default_configuration.TwilioServiceErrorResponse

Twilio error response

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Error message |
| `code` | integer (int32) | yes | Twilio error code |
| `status` | integer (int32) | yes | status code |
| `more_info` | string | yes | More information about the error |

## voice.v2.account_default_configuration.recording.request

Request to create or update an account-wide default Recording configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Optional description. |
| `configuration` | `voice.v2.configuration.recording.configuration` | yes |  |

## voice.v2.account_default_configuration.recording.response

Response for an account-wide default Recording configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | Account SID. |
| `description` | string |  | The description. |
| `date_created` | string (date-time) |  | The created date. |
| `date_updated` | string (date-time) |  | The updated date. |
| `configuration` | `voice.v2.configuration.recording.configuration` |  |  |

## voice.v2.account_default_configuration.request

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | The description |
| `configuration` | object |  |  |

## voice.v2.account_default_configuration.response

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | Account sid |
| `description` | string |  | The description |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `configuration` | object |  |  |

## voice.v2.configuration.TwilioServiceErrorResponse

Twilio error response

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Error message |
| `code` | integer (int32) | yes | Twilio error code |
| `status` | integer (int32) | yes | status code |
| `more_info` | string | yes | More information about the error |

## voice.v2.configuration.recording.composition_policy

The composition configuration for recordings.

| Field | Type | Required | Description |
|---|---|---|---|
| `channels` | string enum: dual, mono |  | The number of channels to be composed. |
| `trim` | string enum: trim-silence, do-not-trim |  | Trim the silence in the recordings. |
| `track` | string enum: inbound, outbound, both |  | The audio track to record for the call. |

## voice.v2.configuration.recording.configuration

Configuration for Twilio Voice Recording Service.

| Field | Type | Required | Description |
|---|---|---|---|
| `configurationType` | string enum: Recording | yes | The configuration type discriminator. Always "Recording" for this resource. |
| `compositionPolicy` | `voice.v2.configuration.recording.composition_policy` |  |  |
| `callRecordingStatusCallback` | `voice.v2.configuration.recording.status_callback` |  |  |
| `conferenceRecordingStatusCallback` | `voice.v2.configuration.recording.status_callback` |  |  |
| `features` | array of `voice.v2.configuration.recording.feature` |  | The features to apply to this recording. |

## voice.v2.configuration.recording.feature

A feature to apply to a recording.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: transcriptionConfiguration | yes | The type of feature. |
| `featureId` | string | yes | The ID of the feature. |
| `description` | string |  | The description of the feature. |

## voice.v2.configuration.recording.request

Request body for creating or updating a Recording Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `unique_name` | string |  | The unique name. |
| `description` | string |  | The description. |
| `configuration` | `voice.v2.configuration.recording.configuration` | yes |  |

## voice.v2.configuration.recording.response

Response body for a Recording Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Configuration Identifier. |
| `account_sid` | string |  | Account sid. |
| `unique_name` | string |  | The unique name. |
| `description` | string |  | The description. |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `configuration` | `voice.v2.configuration.recording.configuration` |  |  |

## voice.v2.configuration.recording.status_callback

Callback configuration for a recording status.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string |  | The recording status callback URL. |
| `method` | string enum: GET, POST |  | The recording status callback method. |
| `events` | array of string enum: in-progress, completed, absent, failed |  | The recording status callback events. |

## voice.v2.configuration.request

| Field | Type | Required | Description |
|---|---|---|---|
| `unique_name` | string |  | The unique name |
| `description` | string |  | The description |
| `configuration` | object |  |  |

## voice.v2.configuration.response

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Configuration Identifier |
| `account_sid` | string |  | Account sid |
| `unique_name` | string |  | The unique name |
| `description` | string |  | The description |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `configuration` | object |  |  |

## voice.v2.configuration.transcription.configuration

Configuration for Twilio Voice Transcription Service. Either transcriptionStatusCallback or conversationConfigurationId (or both) must be provided.

| Field | Type | Required | Description |
|---|---|---|---|
| `configurationType` | string enum: Transcription | yes | The configuration type discriminator. Always "Transcription" for this resource. |
| `transcriptionEngine` | string | yes | The transcription engine provider. Supported values: 'google', 'deepgram', 'twilio_managed'. When using 'twilio_managed', do not specify a speechModel. |
| `speechModel` | string |  | The specific speech model to use for transcription. Valid models depend on transcriptionEngine: For 'google': chirp_2. For 'deepgram': nova-3, nova-2. For 'twilio_managed': twilio_managed. |
| `language` | string | yes | Controls how the ASR handles language. Can be a supported BCP-47 language code, or 'multi' for multilingual code switching (Deepgram engine only). Supported language codes: en-US, en-GB, en-AU, de-DE, fr-FR, it-IT, es-MX, es-ES, es-US, pt-BR, pt-PT, nl-NL, no-NO, pl-PL, sv-SE, da-DK. |
| `transcriptionStatusCallback` | `voice.v2.configuration.transcription.status_callback` |  |  |
| `conversationConfigurationId` | string |  | The ID of the Maestro Conversations Configuration for transcription storage and optional add-ons. |
| `participantDefaults` | array of `voice.v2.configuration.transcription.participant_default` | yes | Default participant roles and channel mappings for diarization and implicit participant creation. Must include exactly 2 participants mapping audioChannelIndex 1 and 2. |

## voice.v2.configuration.transcription.participant_default

Default participant role and channel mapping for diarization and implicit participant creation.

| Field | Type | Required | Description |
|---|---|---|---|
| `audioChannelIndex` | integer | yes | One-based index of the audio channel in a multi-channel recording associated with this role. |
| `type` | string enum: CUSTOMER, HUMAN_AGENT, AI_AGENT | yes | The participant role to apply when inferring participants. |

## voice.v2.configuration.transcription.request

Request body for creating or updating a Transcription Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `unique_name` | string |  | The unique name. |
| `description` | string |  | The description. |
| `configuration` | `voice.v2.configuration.transcription.configuration` | yes |  |

## voice.v2.configuration.transcription.response

Response body for a Transcription Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Configuration Identifier. |
| `account_sid` | string |  | Account sid. |
| `unique_name` | string |  | The unique name. |
| `description` | string |  | The description. |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `configuration` | `voice.v2.configuration.transcription.configuration` |  |  |

## voice.v2.configuration.transcription.status_callback

Callback configuration for notifications when transcription is complete.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string |  | The webhook callback URL. |
| `method` | string enum: POST |  | The HTTP method to use for the webhook callback. |

## voice.v2.paginated_configuration_response

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `voice.v2.configuration.response` |  | The list of Client Configurations |
| `meta` | object |  |  |

## voice.v2.paginated_recording_configuration_response

Paginated list of Recording Configurations.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `voice.v2.configuration.recording.response` |  | The list of Recording Configurations. |
| `meta` | object |  |  |

## voice.v2.paginated_transcription_configuration_response

Paginated list of Transcription Configurations.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `voice.v2.configuration.transcription.response` |  | The list of Transcription Configurations. |
| `meta` | object |  |  |

