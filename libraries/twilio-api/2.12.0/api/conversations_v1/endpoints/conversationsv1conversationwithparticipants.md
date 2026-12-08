# Twilio - Conversations 1.0.0 — ConversationsV1ConversationWithParticipants

## POST /v1/ConversationWithParticipants

operationId: `CreateConversationWithParticipants`

Create a new conversation with the list of participants in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `X-Twilio-Webhook-Enabled` | header | `conversation_with_participants_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `State` | `conversation_with_participants_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |
| `Participant` | array of string |  | The participant to be added to the conversation in JSON format. The JSON object attributes are as parameters in [Participant Resource](https://www.twilio.com/docs/conversations/api/conversation-participant-resource). The maximum number of participants that can be added in a single request is 10. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.conversation_with_participants` |
| 202 | Accepted | `conversations.v1.conversation_with_participants` |

## POST /v1/Services/{ChatServiceSid}/ConversationWithParticipants

operationId: `CreateServiceConversationWithParticipants`

Create a new conversation with the list of participants in your account's default service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_with_participants_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `Attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `State` | `service_conversation_with_participants_enum_state` |  |  |
| `Timers.Inactive` | string |  | ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `Timers.Closed` | string |  | ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `Bindings.Email.Address` | string |  | The default email address that will be used when sending outbound emails in this conversation. |
| `Bindings.Email.Name` | string |  | The default name that will be used when sending outbound emails in this conversation. |
| `Participant` | array of string |  | The participant to be added to the conversation in JSON format. The JSON object attributes are as parameters in [Participant Resource](https://www.twilio.com/docs/conversations/api/conversation-participant-resource). The maximum number of participants that can be added in a single request is 10. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_conversation_with_participants` |
| 202 | Accepted | `conversations.v1.service.service_conversation_with_participants` |
