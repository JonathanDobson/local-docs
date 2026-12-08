# Twilio - Conversations 1.0.0 — ConversationsV1Participant

## GET /v1/Conversations/{ConversationSid}/Participants

operationId: `ListConversationParticipant`

Retrieve a list of all participants of the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for participants. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Conversations/{ConversationSid}/Participants

operationId: `CreateConversationParticipant`

Add a new participant to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `MessagingBinding.Address` | string |  | The address of the participant's device, e.g. a phone or WhatsApp number. Together with the Proxy address, this determines a participant uniquely. This field (with proxy_address) is only null when the participant is interacting from an SDK endpoint (see the 'identity' field). |
| `MessagingBinding.ProxyAddress` | string |  | The address of the Twilio phone number (or WhatsApp number) that the participant is in contact with. This field, together with participant address, is only null when the participant is interacting from an SDK endpoint (see the 'identity' field). |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MessagingBinding.ProjectedAddress` | string |  | The address of the Twilio phone number that is used in Group MMS. Communication mask for the Conversation participant with Identity. |
| `RoleSid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.conversation.conversation_participant` |

## GET /v1/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `FetchConversationParticipant`

Fetch a participant of the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Alternatively, you can pass a Participant's `identity` rather than the SID. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_participant` |

## POST /v1/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `UpdateConversationParticipant`

Update an existing participant in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `RoleSid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |
| `MessagingBinding.ProxyAddress` | string |  | The address of the Twilio phone number that the participant is in contact with. 'null' value will remove it. |
| `MessagingBinding.ProjectedAddress` | string |  | The address of the Twilio phone number that is used in Group MMS. 'null' value will remove it. |
| `Identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `LastReadMessageIndex` | integer |  | Index of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |
| `LastReadTimestamp` | string |  | Timestamp of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_participant` |

## DELETE /v1/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `DeleteConversationParticipant`

Remove a participant from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Participants

operationId: `ListServiceConversationParticipant`

Retrieve a list of all participants of the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for participants. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Participants

operationId: `CreateServiceConversationParticipant`

Add a new participant to the conversation in a specific service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the [Conversation SDK](https://www.twilio.com/docs/conversations/sdk-overview) to communicate. Limited to 256 characters. |
| `MessagingBinding.Address` | string |  | The address of the participant's device, e.g. a phone or WhatsApp number. Together with the Proxy address, this determines a participant uniquely. This field (with `proxy_address`) is only null when the participant is interacting from an SDK endpoint (see the `identity` field). |
| `MessagingBinding.ProxyAddress` | string |  | The address of the Twilio phone number (or WhatsApp number) that the participant is in contact with. This field, together with participant address, is only null when the participant is interacting from an SDK endpoint (see the `identity` field). |
| `DateCreated` | string (date-time) |  | The date on which this resource was created. |
| `DateUpdated` | string (date-time) |  | The date on which this resource was last updated. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set `{}` will be returned. |
| `MessagingBinding.ProjectedAddress` | string |  | The address of the Twilio phone number that is used in Group MMS. |
| `RoleSid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_conversation.service_conversation_participant` |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `FetchServiceConversationParticipant`

Fetch a participant of the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. Alternatively, you can pass a Participant's `identity` rather than the SID. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_participant` |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `UpdateServiceConversationParticipant`

Update an existing participant in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DateCreated` | string (date-time) |  | The date on which this resource was created. |
| `DateUpdated` | string (date-time) |  | The date on which this resource was last updated. |
| `Identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the [Conversation SDK](https://www.twilio.com/docs/conversations/sdk-overview) to communicate. Limited to 256 characters. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set `{}` will be returned. |
| `RoleSid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |
| `MessagingBinding.ProxyAddress` | string |  | The address of the Twilio phone number that the participant is in contact with. 'null' value will remove it. |
| `MessagingBinding.ProjectedAddress` | string |  | The address of the Twilio phone number that is used in Group MMS. 'null' value will remove it. |
| `LastReadMessageIndex` | integer |  | Index of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |
| `LastReadTimestamp` | string |  | Timestamp of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_participant` |

## DELETE /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Participants/{Sid}

operationId: `DeleteServiceConversationParticipant`

Remove a participant from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_participant_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
