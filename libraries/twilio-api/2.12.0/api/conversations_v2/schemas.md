# Conversation Orchestrator 2.0.0 — schemas

## conversations.v2.action

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique identifier for this Action. |
| `type` | string | yes | The type of action: action-send-message or action-start-flow. |
| `status` | `conversations.v2.action_status` | yes | Current status of the Action. - PENDING: Action accepted, awaiting downstream confirmation - COMPLETED: Downstream backend confirmed the action (for START_FLOW, the Studio Flow was triggered) - FAILED: Downstream backend reported a failure |
| `conversationId` | string | yes | The conversation this action belongs to. |
| `related` | object |  | Named identifiers from downstream. For SEND_MESSAGE: - messageSid: The downstream message SID (present when PENDING or COMPLETED) - communicationId: The Communication ID (present when COMPLETED) For START_FLOW: - executionSid: The Studio Flow execution SID (present when COMPLETED) |
| `createdAt` | string (date-time) | yes | Timestamp when the action was created. |
| `updatedAt` | string (date-time) |  | Timestamp when the action was last updated. |
| `completedAt` | string (date-time) |  | Timestamp when the action reached a terminal status. |
| `failureReason` | string |  | Human-readable failure reason. Null unless status is FAILED. |

## conversations.v2.action_status

Lifecycle status of an Action.

Type: string enum: PENDING, COMPLETED, FAILED

## conversations.v2.address

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | `conversations.v2.channel` | yes | The channel for Communication. |
| `address` | string | yes | The address value formatted according to channel type: - SMS/VOICE: E.164 phone number (such as "+18005550100") - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100") - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100") - CHAT: Customer-defined string identifier |
| `channelId` | string |  | Channel-specific ID for correlating Communications. |

## conversations.v2.agent_connect_handler

Connects the answered call to an AI agent over ConversationRelay.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: AGENT_CONNECT | yes | Handler type. Accepted values: AGENT_CONNECT. |
| `greeting` | `conversations.v2.send_content` |  | Spoken as the relay's welcome greeting. Not `content` - no Communication is delivered. |
| `relayUrl` | string | yes | Relay endpoint the answered call connects to. This is what addresses the agent, so it is supplied whole. |
| `relay` | `conversations.v2.relay_settings` |  |  |

## conversations.v2.call_settings

Curated passthrough to Twilio Voice POST /Calls.

| Field | Type | Required | Description |
|---|---|---|---|
| `machineDetection` | string |  | Answering-machine detection. `Enable` or `DetectMessageEnd`. |
| `timeout` | integer |  | Seconds to let the call ring before giving up. |

## conversations.v2.capability

A cross-domain operation or data flow that accounts can subscribe to.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique Capability identifier. |
| `name` | string | yes | Human-readable Capability name. |
| `domainId` | string | yes | Identifier of the domain that owns the Capability. |
| `description` | string |  | Human-readable description of the Capability. |
| `status` | string enum: ACTIVE, DEPRECATED | yes | Lifecycle status of the Capability. |
| `visibility` | string enum: PUBLIC, INTERNAL | yes | Whether the Capability is available publicly or only to internal consumers. |
| `policyRef` | string | yes | Identifier for the Cedar policy that controls this Capability. |
| `schemaRef` | string | yes | Identifier for the Cedar schema that defines this Capability. |
| `version` | integer | yes | Optimistic-locking version. |
| `createdAt` | string (date-time) | yes | Timestamp when the Capability was created. |
| `updatedAt` | string (date-time) | yes | Timestamp when the Capability was last updated. |
| `subscriptionPrincipalSchema` | object |  | JSON Schema describing the principal accepted by subscriptions to this Capability. |

## conversations.v2.capability_list

| Field | Type | Required | Description |
|---|---|---|---|
| `capabilities` | array of `conversations.v2.capability` | yes |  |

## conversations.v2.capture_rule

Defines a capture rule with from and to addresses. Supports wildcard `*` for omnidirectional matching.

| Field | Type | Required | Description |
|---|---|---|---|
| `from` | string | yes | The from address. Use `*` for wildcard to match any from address. |
| `to` | string | yes | The to address. Use `*` for wildcard to match any to address. |
| `metadata` | object |  | Additional matching criteria for the capture rule. For voice calls, can include `callType` (`PSTN`, `SIP`, and similar). |

## conversations.v2.channel

Channel type for a Communication address.

Type: string enum: VOICE, SMS, RCS, EMAIL, WHATSAPP, CHAT, VIDEO

## conversations.v2.channel_setting

Configuration settings for a specific channel type.

| Field | Type | Required | Description |
|---|---|---|---|
| `statusTimeouts` | `conversations.v2.status_timeouts` |  |  |
| `captureRules` | array of `conversations.v2.capture_rule` |  | Array of capture rules with from/to addresses and optional metadata. Use `*` for wildcard matching in either direction. |

## conversations.v2.channel_settings

Channel-specific parameters forwarded as-is to the downstream sending service.
Allows passing backend-specific fields without requiring API changes.

Type: object

## conversations.v2.communication

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Communication ID. |
| `conversationId` | string | yes | Conversation ID. |
| `accountId` | string | yes | Account ID. |
| `author` | `conversations.v2.participant_address` | yes |  |
| `content` | oneOf(`conversations.v2.content_text`, `conversations.v2.content_transcription`) | yes | The content of the Communication using type field for discrimination. |
| `channelId` | string |  | Channel-specific reference ID. |
| `resourceId` | string |  | External resource identifier for this Communication (e.g. MessageSid for SMS/RCS/WhatsApp, TranscriptionSid + MessageIndex for Voice). When set, used for Communication deduplication/uniqueness within a Conversation. |
| `recipients` | array of allOf(`conversations.v2.participant_address`, object) | yes | Communication recipients. |
| `createdAt` | string (date-time) |  | Timestamp when this Communication was created. |
| `updatedAt` | string (date-time) |  | Timestamp when this Communication was last updated. |
| `occurredAt` | string (date-time) |  | ISO 8601 timestamp when the communication occurred. |

## conversations.v2.communication_endpoint

Endpoint for a communication participant. Supports three resolution modes:

1. **participantId + channel**: Resolves address from participant's registered addresses
2. **participantId only**: Resolves when participant has exactly one address
3. **address + channel**: Uses explicit address (for new recipients or cross-channel)

| Field | Type | Required | Description |
|---|---|---|---|
| `participantId` | string |  | Participant ID to resolve address from. When provided, Conversations looks up the participant's registered addresses and selects based on channel. |
| `address` | string |  | Explicit address formatted according to channel type: - SMS/VOICE: E.164 phone number (such as "+18005550100") - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100") - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100") - CHAT: Customer-defined string identifier |
| `channel` | `conversations.v2.send_channel` |  | Channel type. Required when participantId has multiple addresses or when using explicit address. |

## conversations.v2.configuration

Configuration for Conversations.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Configuration ID. |
| `displayName` | string | yes | A human-readable name for the configuration. Limited to 32 characters. |
| `description` | string | yes | Human-readable description for the Configuration. Allows spaces and special characters, typically limited to a paragraph of text. This serves as a descriptive field rather than just a name. |
| `conversationGroupingType` | `conversations.v2.conversation_grouping_type` | yes |  |
| `memoryStoreId` | string | yes | Memory Store ID for Profile resolution. |
| `channelSettings` | `conversations.v2.configuration_channel_settings` |  | Channel-specific configuration settings including timeout settings and capture rules. |
| `statusCallbacks` | array of `conversations.v2.status_callback_config` |  | List of default webhook configurations applied to Conversations under this Configuration. |
| `intelligenceConfigurationIds` | array of string |  | A list of Conversational Intelligence configuration IDs. |
| `memoryExtractionEnabled` | boolean |  | Whether memory extraction is enabled for conversations under this configuration. Defaults to false. |
| `conversationsV1Bridge` | `conversations.v2.conversations_v1_bridge` |  | Configuration for Conversations V1 bridge. When set, messaging channels route through Conversations V1. Use this to integrate with existing Conversations V1 applications. |
| `createdAt` | string (date-time) |  | Timestamp when this Configuration was created. |
| `updatedAt` | string (date-time) |  | Timestamp when this Configuration was last updated. |
| `version` | integer (int64) |  | Version number used for optimistic locking. |

## conversations.v2.configuration_channel_settings

Channel-specific configuration settings by channel type. Keys should be valid channel types (`VOICE`, `SMS`, `RCS`, `WHATSAPP`, `CHAT`).

Type: object

## conversations.v2.content_text

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: TEXT | yes | Content type discriminator. |
| `text` | string | yes | Message text content. |

## conversations.v2.content_transcription

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: TRANSCRIPTION | yes | Content type discriminator. |
| `text` | string | yes | Transcribed text. |
| `transcription` | object |  | Transcription metadata. |

## conversations.v2.context

A Context on a Conversation.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Context ID. |
| `conversationId` | string | yes | Conversation ID. |
| `accountId` | string | yes | Account ID. |
| `createdAt` | string (date-time) | yes | Timestamp when this Context was created. |
| `data` | object | yes | Any JSON object, with no schema enforcement. Limited to 32 KB serialized. Clients interpret their own data. |

## conversations.v2.context_request

A Context payload.

| Field | Type | Required | Description |
|---|---|---|---|
| `data` | object | yes | Any JSON object, with no schema enforcement. Limited to 32 KB serialized. Clients interpret their own data. |

## conversations.v2.conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Conversation ID. |
| `accountId` | string | yes | Account ID. |
| `configurationId` | string |  | Configuration ID. Null when the Conversation was created with an inline configuration. |
| `status` | `conversations.v2.conversation_status` |  | Conversation status. |
| `name` | string |  | Conversation name. |
| `createdAt` | string (date-time) |  | Timestamp when this Conversation was created. |
| `updatedAt` | string (date-time) |  | Timestamp when this Conversation was last updated. |
| `configuration` | object |  | Full configuration settings for this Conversation. |
| `metadata` | `conversations.v2.metadata` |  | Customer-managed key-value metadata for this Conversation. |
| `participants` | array of `conversations.v2.participant` |  | Participants in this Conversation. |

## conversations.v2.conversation_grouping_type

Type of Conversation grouping strategy:
- `GROUP_BY_PROFILE`: Groups Communications by resolved Profile from the Memory Store.
  A Profile is looked up or created for `CUSTOMER` Participant types. All Communications from the same Profile are in the same Conversation, regardless of address or channel.
- `GROUP_BY_PARTICIPANT_ADDRESSES`: Groups Communications by Participant addresses across all channels.
  A customer using +18005550100 will be in the same Conversation whether they contact by SMS, WhatsApp, or RCS.
- `GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE`: Groups Communications by both Participant addresses AND channel.
  A customer using +18005550100 by SMS will be in a different Conversation than the same customer by Voice.

Type: string enum: GROUP_BY_PROFILE, GROUP_BY_PARTICIPANT_ADDRESSES, GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE

## conversations.v2.conversation_status

Lifecycle status of a Conversation.

Type: string enum: ACTIVE, INACTIVE, CLOSED

## conversations.v2.conversation_workflow

A Workflow associated with a Conversation.

| Field | Type | Required | Description |
|---|---|---|---|
| `flowId` | string | yes | The Studio Flow to run. |

## conversations.v2.conversations_v1_bridge

Configuration for Conversations V1 bridge. When set, messaging channels route through Conversations V1. Use this to integrate with existing Conversations V1 applications.

| Field | Type | Required | Description |
|---|---|---|---|
| `serviceId` | string | yes | The Conversations V1 Service SID (IS prefix). One configuration per V1 Service SID. |

## conversations.v2.create_capability_request

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | Human-readable Capability name. |
| `domainId` | string | yes | Identifier of the domain that owns the Capability. |
| `description` | string |  | Human-readable description of the Capability. |
| `visibility` | string enum: PUBLIC, INTERNAL |  | Whether the Capability is available publicly or only to internal consumers. |
| `policyRef` | string | yes | Identifier for a pre-registered Cedar policy supported by the Capabilities API. |
| `schemaRef` | string | yes | Identifier for a pre-registered Cedar schema supported by the Capabilities API. |

## conversations.v2.create_conversation_action_request

The single action dispatched once the Conversation is created, selected by `type`.

Type: oneOf(`conversations.v2.start_conversation_send_message_action`, `conversations.v2.start_conversation_start_flow_action`)

## conversations.v2.create_import_request

| Field | Type | Required | Description |
|---|---|---|---|
| `sources` | array of object | yes | Sources to import from. Each type can appear once. |

## conversations.v2.import

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `status` | `conversations.v2.import_status` | yes |  |
| `sources` | array of `conversations.v2.import_source` | yes |  |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |
| `completedAt` | string (date-time) |  | Only present once the import has finished. |
| `failureReason` | string |  | Why the import failed. Only present when status is FAILED. |

## conversations.v2.import_list

| Field | Type | Required | Description |
|---|---|---|---|
| `imports` | array of `conversations.v2.import` | yes |  |
| `meta` | object | yes |  |

## conversations.v2.import_outcome

What happened to one recording or Classic conversation in the import.

| Field | Type | Required | Description |
|---|---|---|---|
| `sourceType` | `conversations.v2.import_source_type` | yes |  |
| `resourceId` | string | yes | The recording SID or Classic conversation SID. |
| `status` | `conversations.v2.import_outcome_status` | yes |  |
| `failureReason` | `conversations.v2.import_outcome_failure_reason` |  |  |
| `conversationId` | string |  | The conversation the resource was imported into, when there is one. |
| `importedCommunicationCount` | integer |  | Communications created from the Classic conversation. Only present for a completed Classic conversation. |
| `conversationClosed` | boolean |  | Whether the import closed the conversation. Only present for a completed Classic conversation. |
| `audioSeconds` | integer |  | Seconds of audio sent for transcription; 0 when none was sent. Only present for a recording. |

## conversations.v2.import_outcome_failure_reason

Why a resource was skipped or failed.

Type: string enum: NOT_DUAL_CHANNEL, DURATION_OUT_OF_RANGE, OVER_LIMIT, OVER_BYTE_CAP, OVER_PAGE_CAP, NOT_COMPLETED, NOT_AVAILABLE, PARTICIPANT_ADDRESS_UNRESOLVED, NO_CALL, TOO_FEW_PARTICIPANTS, RECORDING_IMPORT_FAILED, TRANSCRIPTION_FAILED

## conversations.v2.import_outcome_list

| Field | Type | Required | Description |
|---|---|---|---|
| `outcomes` | array of `conversations.v2.import_outcome` | yes |  |
| `meta` | object | yes |  |
| `status` | `conversations.v2.import_status` |  |  |

## conversations.v2.import_outcome_status

What happened to one resource. COMPLETED: imported. SKIPPED: not imported, by rule or limit. FAILED: an import was attempted, or could not start, and did not succeed.

Type: string enum: COMPLETED, SKIPPED, FAILED

## conversations.v2.import_progress

Item counts for one source.

| Field | Type | Required | Description |
|---|---|---|---|
| `completed` | integer |  |  |
| `skipped` | integer |  |  |
| `failed` | integer |  |  |
| `inFlight` | integer |  |  |

## conversations.v2.import_source

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `conversations.v2.import_source_type` | yes |  |
| `status` | `conversations.v2.import_status` | yes |  |
| `progress` | `conversations.v2.import_progress` | yes |  |
| `failureReason` | string |  | Why this source failed. Only present when status is FAILED. |

## conversations.v2.import_source_type

Where the import reads data from.

Type: string enum: VOICE_RECORDINGS, CONVERSATIONS_CLASSIC

## conversations.v2.import_status

Lifecycle status of an import or one of its sources.

Type: string enum: PENDING, COMPLETED, FAILED, CANCELED

## conversations.v2.metadata

Customer-managed key-value pairs. Maximum 8 entries; keys up to 128 characters allowing alphanumeric characters, periods, underscores, and dashes; values up to 512 characters.

Type: object

## conversations.v2.operation_accepted

Slim response for an accepted long-running operation.

| Field | Type | Required | Description |
|---|---|---|---|
| `statusUrl` | string (uri) | yes | URL to poll for operation status. |
| `related` | object |  | Named resource identifiers associated with this operation. Keys depend on the operation type: - config-create, config-update, config-delete: configurationId - conversation-delete: conversationId |

## conversations.v2.operation_status

Status of a long-running operation.

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string | yes | Unique identifier for the long-running operation. |
| `status` | `conversations.v2.operation_status_value` | yes | Current status of the operation. |
| `createdAt` | string (date-time) | yes | Timestamp when the operation was created. |
| `completedAt` | string (date-time) |  | Timestamp when the operation completed. Only present for completed or failed operations. |
| `statusUrl` | string (uri) | yes | URL to poll for operation status. |
| `error` | object |  | Error details if the operation failed. Follows RFC 9457 Problem Details. |
| `related` | object |  | Named resource identifiers associated with this operation. Keys depend on the operation type: - config-create, config-update, config-delete: configurationId - conversation-delete: conversationId |

## conversations.v2.operation_status_value

Lifecycle status of a long-running operation.

Type: string enum: PENDING, COMPLETED, FAILED

## conversations.v2.participant

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Participant ID. |
| `conversationId` | string | yes | Conversation ID. |
| `accountId` | string | yes | Account ID. |
| `name` | string |  | Participant display name. |
| `type` | `conversations.v2.participant_type` |  | Type of Participant in the Conversation. |
| `profileId` | string |  | Profile ID. Note: This field is only resolved for `CUSTOMER` participant types, not for `HUMAN_AGENT` or `AI_AGENT` participants. |
| `addresses` | array of `conversations.v2.address` |  | Communication addresses for this Participant. Address format varies by channel: - SMS/VOICE: E.164 phone number (such as "+18005550100") - EMAIL: Email address (such as "user@example.com") - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100") - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100") |
| `createdAt` | string (date-time) |  | Timestamp when this Participant was created. |
| `updatedAt` | string (date-time) |  | Timestamp when this Participant was last updated. |

## conversations.v2.participant_address

| Field | Type | Required | Description |
|---|---|---|---|
| `address` | string | yes | The address value formatted according to channel type: - SMS/VOICE: E.164 phone number (such as "+18005550100") - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100") - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100") - CHAT: Customer-defined string identifier |
| `channel` | `conversations.v2.channel` | yes | Channel type for the Participant address. |
| `participantId` | string |  | Participant ID associated with this address. |

## conversations.v2.participant_type

Type of Participant in the Conversation.

Type: string enum: HUMAN_AGENT, CUSTOMER, AI_AGENT, AGENT, UNKNOWN

## conversations.v2.patch_conversation_configuration

Partial configuration update for an existing conversation. Only statusCallbacks can be modified.

| Field | Type | Required | Description |
|---|---|---|---|
| `statusCallbacks` | array of `conversations.v2.status_callback_config` |  | List of webhook configurations for this conversation. Send an empty array to clear all callbacks and stop webhook delivery. |

## conversations.v2.recipient_delivery_status

Delivery status of a Communication to a recipient.
- INITIATED: Communication is initiated to be sent at a future time
- IN_PROGRESS: Communication is in the process of being sent
- DELIVERED: Provider confirms the Communication has been delivered
- READ: Recipient has read the Communication (channels that support read receipts, e.g. WhatsApp, RCS)
- FAILED: Communication could not be sent or delivered
- COMPLETED: Deprecated and unused. Never emitted; do not rely on this value.

Type: string enum: INITIATED, IN_PROGRESS, DELIVERED, READ, COMPLETED, FAILED

## conversations.v2.redaction_configuration_id

The ID of the redaction configuration applied to communications in this configuration's conversations.

Type: string

## conversations.v2.relay_settings

Per-call ConversationRelay session settings. Strings rather than enums because Voice owns the accepted values.

| Field | Type | Required | Description |
|---|---|---|---|
| `language` | string |  | BCP-47 language tag for the session. |
| `ttsProvider` | string |  | Text-to-speech provider for the session. |
| `voice` | string |  | Provider-specific voice identifier. |
| `interruptible` | string |  | Whether and how the caller may interrupt the agent. |

## conversations.v2.send_address

| Field | Type | Required | Description |
|---|---|---|---|
| `address` | string | yes | The address value formatted according to channel type: - SMS: E.164 phone number (such as "+18005550100") - WHATSAPP: Phone number with whatsapp prefix (such as "whatsapp:+18005550100") - RCS: Sender ID or phone number with rcs prefix (such as "rcs:brand_acme_agent" or "rcs:+18005550100") - CHAT: Customer-defined string identifier |
| `channel` | `conversations.v2.send_channel` | yes | Channel type for sending communications. Note: VOICE is receive-only and not supported for send operations. |
| `participantId` | string |  | Optional Participant ID. If omitted, the system will resolve or create the participant based on address and channel. |

## conversations.v2.send_channel

Channel type for sending a Communication. Note: VOICE is receive-only and not supported for send operations.

Type: string enum: SMS, RCS, WHATSAPP, CHAT

## conversations.v2.send_content

Content for a send action. Supports text, templates, and media.

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string |  | Plain text message body. |
| `contentId` | string |  | Content template ID (HX... format). When provided, the template is rendered with the variables map and sent to the recipient. |
| `variables` | object |  | Variables to substitute into the content template. Keys must match placeholders defined in the template. |
| `mediaUrls` | array of string (uri) |  | URLs of media attachments to include with the message. |

## conversations.v2.send_message_action_request

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes | Action type discriminator. Accepted values: SEND_MESSAGE. |
| `payload` | `conversations.v2.send_message_payload` | yes |  |

## conversations.v2.send_message_content

Content for a SEND_MESSAGE action.

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string |  | Plain text message body. |
| `contentId` | string |  | Content template ID (HX... format). When provided, the template is rendered with the variables map and sent to the recipient. |
| `variables` | object |  | Variables to substitute into the content template. |
| `mediaUrls` | array of string (uri) |  | URLs of media attachments to include with the message. |

## conversations.v2.send_message_participant

Identifies a participant for an Action. Supports three resolution modes:
1. participantId + channel: Resolves address from participant's registered addresses
2. participantId only: Resolves when participant has exactly one address
3. address + channel: Uses explicit address

| Field | Type | Required | Description |
|---|---|---|---|
| `participantId` | string |  | Participant ID to resolve address from. |
| `address` | string |  | Explicit address formatted according to channel type. |
| `channel` | `conversations.v2.channel` |  | Channel type for address resolution. |

## conversations.v2.send_message_payload

| Field | Type | Required | Description |
|---|---|---|---|
| `from` | `conversations.v2.send_message_participant` | yes |  |
| `to` | array of `conversations.v2.send_message_participant` | yes | The recipients of this action. |
| `content` | `conversations.v2.send_message_content` | yes |  |
| `channelSettings` | `conversations.v2.channel_settings` |  |  |

## conversations.v2.start_conversation_action

The Action created by the StartConversation action. Type-less: the created
Conversation and downstream channel identifiers live in the `related` map (not at
the top level) so they remain valid across the full lifecycle.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique identifier for this Action. |
| `status` | `conversations.v2.action_status` | yes | Current status of the Action. - PENDING: Action accepted; Conversation creation and dispatch in progress - COMPLETED: Downstream backend confirmed dispatch - FAILED: Conversation creation or dispatch reported a failure (see failureReason) |
| `related` | object |  | Named identifiers, populated as the asynchronous work completes and varying by action type: - conversationId: The created Conversation - channelId: The downstream channel identifier, for SEND_MESSAGE - executionSid: The Studio Flow execution started for the Conversation, for START_FLOW - callId: The Call SID of the outbound call, for CALL Absent from the 202 response (returned as an empty map). |
| `createdAt` | string (date-time) | yes | Timestamp when the Action was created. |
| `updatedAt` | string (date-time) |  | Timestamp when the Action was last updated. |
| `completedAt` | string (date-time) |  | Timestamp when the Action reached a terminal status. Null until the Action reaches one. |
| `failureReason` | string |  | Human-readable failure reason. Null unless status is FAILED. |

## conversations.v2.start_conversation_action_request

The single action dispatched once the Conversation is created, selected by `type`.

Type: oneOf(`conversations.v2.start_conversation_send_message_action`, `conversations.v2.start_conversation_start_flow_action`, `conversations.v2.start_conversation_call_action`)

## conversations.v2.start_conversation_address

A channel address for a Participant on the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | `conversations.v2.channel` | yes | Channel this address belongs to. |
| `address` | string | yes | Address formatted for the channel: E.164 for SMS/VOICE, `whatsapp:` or `rcs:` prefixed for those channels, a customer-defined string for CHAT. |

## conversations.v2.start_conversation_call_action

Places an outbound call on the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: CALL | yes | Action type discriminator. Accepted values: CALL. |
| `payload` | `conversations.v2.start_conversation_call_payload` | yes |  |

## conversations.v2.start_conversation_call_payload

Outbound call to place for the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `handler` | `conversations.v2.agent_connect_handler` | yes | Where the answered call's instructions come from. |
| `from` | `conversations.v2.start_conversation_participant_selector` |  | Caller the call is placed as. Defaults to the roster's only agent-typed Participant. |
| `to` | `conversations.v2.start_conversation_participant_selector` |  | Party the call is placed to. Defaults to the roster's only `CUSTOMER` Participant. |
| `parameters` | object |  | Key/value pairs passed through to the handler that answers the call. |
| `callSettings` | `conversations.v2.call_settings` |  |  |

## conversations.v2.start_conversation_configuration

Per-Conversation overrides applied on top of the Configuration named by `configurationId`.

| Field | Type | Required | Description |
|---|---|---|---|
| `statusCallbacks` | array of `conversations.v2.status_callback_config` |  | Webhook configurations for Conversation-level events on this Conversation. |

## conversations.v2.start_conversation_participant

A party on the Conversation. The dispatched `action` refers to Participants by `name`.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | Display name for this Participant, and the handle the action's `from` and `to` select it by. Must be unique within the request. |
| `type` | `conversations.v2.participant_type` |  | Type of Participant in the Conversation. |
| `profileId` | string |  | Profile to associate with this Participant, instead of resolving one from the addresses. |
| `addresses` | array of `conversations.v2.start_conversation_address` |  | Channel addresses this Participant can be reached on. |

## conversations.v2.start_conversation_participant_selector

Points at one entry in `participants` by its `name`.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The `name` of a Participant declared in `participants`. |

## conversations.v2.start_conversation_request

Creates a Conversation from a Participant roster and dispatches one action on it.

| Field | Type | Required | Description |
|---|---|---|---|
| `configurationId` | string | yes | Configuration governing grouping, timeouts, and channel configuration. |
| `name` | string |  | Human-readable name for the Conversation. |
| `participants` | array of `conversations.v2.start_conversation_participant` | yes | Everyone taking part. The dispatched action selects its actors from this roster. |
| `action` | `conversations.v2.start_conversation_action_request` | yes | The action to dispatch once the Conversation is created. |
| `configuration` | `conversations.v2.start_conversation_configuration` |  | Per-Conversation overrides applied on top of the Configuration. |

## conversations.v2.start_conversation_send_message_action

Sends a message on the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: SEND_MESSAGE | yes | Action type discriminator. Accepted values: SEND_MESSAGE. |
| `channel` | `conversations.v2.send_channel` | yes | Channel the message is sent on. |
| `payload` | `conversations.v2.start_conversation_send_message_payload` | yes |  |

## conversations.v2.start_conversation_send_message_payload

Message to send on the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `from` | `conversations.v2.start_conversation_participant_selector` |  | Sender. Defaults to the roster's only agent-typed Participant. |
| `to` | array of `conversations.v2.start_conversation_participant_selector` |  | The single recipient (1:1). Defaults to the roster's only `CUSTOMER` Participant. |
| `content` | `conversations.v2.send_content` | yes | Message content to send. |
| `channelSettings` | `conversations.v2.channel_settings` |  |  |

## conversations.v2.start_conversation_start_flow_action

Hands the Conversation being started to a Studio Flow.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: START_FLOW | yes | Action type discriminator. Accepted values: START_FLOW. |
| `payload` | `conversations.v2.start_conversation_start_flow_payload` | yes |  |

## conversations.v2.start_conversation_start_flow_payload

Studio Flow to execute for the Conversation being started.

| Field | Type | Required | Description |
|---|---|---|---|
| `flowId` | string | yes | Studio Flow to execute. |
| `from` | `conversations.v2.start_conversation_participant_selector` |  | Actor the Flow runs as. Defaults to the roster's only agent-typed Participant. |
| `to` | `conversations.v2.start_conversation_participant_selector` |  | Actor the Flow targets. Defaults to the roster's only `CUSTOMER` Participant. |
| `parameters` | object |  | Key/value pairs passed through to the Studio Flow execution. |

## conversations.v2.status_callback_config

Default webhook configuration for Conversation-level events under this Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) | yes | Destination URL for webhooks. |
| `method` | string enum: POST, GET |  | HTTP method used to invoke the webhook URL. |

## conversations.v2.status_timeouts

Timeout settings for channel status transitions.

| Field | Type | Required | Description |
|---|---|---|---|
| `inactive` | integer |  | Inactivity timeout in minutes. |
| `closed` | integer |  | Close timeout in minutes. |

## conversations.v2.update_import_request

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string enum: CANCELED | yes | The status to move the import to. Only CANCELED is supported. |

