# Twilio - Api 1.0.0 — Api20100401CallTranscription

## POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Transcriptions.json

operationId: `CreateRealtimeTranscription`

Create a Transcription

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Transcription resource. |
| `CallSid` | path | string | yes | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Transcription resource is associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Name` | string |  | The user-specified name of this Transcription, if one was given when the Transcription was created. This may be used to stop the Transcription. |
| `Track` | `realtime_transcription_enum_track` |  |  |
| `StatusCallbackUrl` | string (uri) |  | Absolute URL of the status callback. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The http method for the status_callback (one of GET, POST). |
| `InboundTrackLabel` | string |  | Friendly name given to the Inbound Track |
| `OutboundTrackLabel` | string |  | Friendly name given to the Outbound Track |
| `PartialResults` | boolean |  | Indicates if partial results are going to be sent to the customer |
| `LanguageCode` | string |  | Language code used by the transcription engine, specified in [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) format |
| `TranscriptionEngine` | string |  | Definition of the transcription engine to be used, among those supported by Twilio |
| `ProfanityFilter` | boolean |  | indicates if the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks |
| `SpeechModel` | string |  | Recognition model used by the transcription engine, among those supported by the provider |
| `Hints` | string |  | A Phrase contains words and phrase "hints" so that the speech recognition engine is more likely to recognize them. |
| `EnableAutomaticPunctuation` | boolean |  | The provider will add punctuation to recognition result |
| `IntelligenceService` | string |  | The SID or unique name of the [Intelligence Service](https://www.twilio.com/docs/conversational-intelligence/api/service-resource) for persisting transcripts and running post-call Language Operators |
| `ConversationConfiguration` | string |  | The ID of the Conversations Configuration for customizing conversation behavior in Intelligence Service |
| `ConversationId` | string |  | The ID of the Conversation for associating this Transcription with an existing Conversation in Intelligence Service |
| `TranscriptionConfigurationId` | string |  | The ID of the RealTimeTranscription Configuration for configuring all the non-default behaviors in one go. |
| `EnableProviderData` | boolean |  | Whether the callback includes raw provider data. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.call.realtime_transcription` |

## POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Transcriptions/{Sid}.json

operationId: `UpdateRealtimeTranscription`

Stop a Transcription using either the SID of the Transcription resource or the `name` used when creating the resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Transcription resource. |
| `CallSid` | path | string | yes | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Transcription resource is associated with. |
| `Sid` | path | string | yes | The SID of the Transcription resource, or the `name` used when creating the resource |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `realtime_transcription_enum_update_status` | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.call.realtime_transcription` |
