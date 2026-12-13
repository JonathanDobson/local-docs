# Twilio - Conversations 1.0.0 — ConversationsV1Webhook

## GET /v1/Configuration/Webhooks

operationId: `FetchConfigurationWebhook`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration.configuration_webhook` |

## POST /v1/Configuration/Webhooks

operationId: `UpdateConfigurationWebhook`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Method` | string |  | The HTTP method to be used when sending a webhook request. |
| `Filters` | array of string |  | The list of webhook event triggers that are enabled for this Service: `onMessageAdded`, `onMessageUpdated`, `onMessageRemoved`, `onMessageAdd`, `onMessageUpdate`, `onMessageRemove`, `onConversationUpdated`, `onConversationRemoved`, `onConversationAdd`, `onConversationAdded`, `onConversationRemove`, `onConversationUpdate`, `onConversationStateUpdated`, `onParticipantAdded`, `onParticipantUpdated`, `onParticipantRemoved`, `onParticipantAdd`, `onParticipantRemove`, `onParticipantUpdate`, `onDeliveryUpdated`, `onUserAdded`, `onUserUpdate`, `onUserUpdated` |
| `PreWebhookUrl` | string |  | The absolute url the pre-event webhook request should be sent to. |
| `PostWebhookUrl` | string |  | The absolute url the post-event webhook request should be sent to. |
| `Target` | `configuration_webhook_enum_target` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration.configuration_webhook` |

## GET /v1/Conversations/{ConversationSid}/Webhooks

operationId: `ListConversationScopedWebhook`

Retrieve a list of all webhooks scoped to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 5, and the maximum is 5. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Conversations/{ConversationSid}/Webhooks

operationId: `CreateConversationScopedWebhook`

Create a new webhook scoped to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Target` | `conversation_scoped_webhook_enum_target` | yes |  |
| `Configuration.Url` | string |  | The absolute url the webhook request should be sent to. |
| `Configuration.Method` | `conversation_scoped_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The list of events, firing webhook event for this Conversation. |
| `Configuration.Triggers` | array of string |  | The list of keywords, firing webhook event for this Conversation. |
| `Configuration.FlowSid` | string |  | The studio flow SID, where the webhook should be sent to. |
| `Configuration.ReplayAfter` | integer |  | The message index for which and it's successors the webhook will be replayed. Not set by default |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.conversation.conversation_scoped_webhook` |

## GET /v1/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `FetchConversationScopedWebhook`

Fetch the configuration of a conversation-scoped webhook

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_scoped_webhook` |

## POST /v1/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `UpdateConversationScopedWebhook`

Update an existing conversation-scoped webhook

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration.Url` | string |  | The absolute url the webhook request should be sent to. |
| `Configuration.Method` | `conversation_scoped_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The list of events, firing webhook event for this Conversation. |
| `Configuration.Triggers` | array of string |  | The list of keywords, firing webhook event for this Conversation. |
| `Configuration.FlowSid` | string |  | The studio flow SID, where the webhook should be sent to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_scoped_webhook` |

## DELETE /v1/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `DeleteConversationScopedWebhook`

Remove an existing webhook scoped to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Webhooks

operationId: `ListServiceConversationScopedWebhook`

Retrieve a list of all webhooks scoped to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 5, and the maximum is 5. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Webhooks

operationId: `CreateServiceConversationScopedWebhook`

Create a new webhook scoped to the conversation in a specific service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Target` | `service_conversation_scoped_webhook_enum_target` | yes |  |
| `Configuration.Url` | string |  | The absolute url the webhook request should be sent to. |
| `Configuration.Method` | `service_conversation_scoped_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The list of events, firing webhook event for this Conversation. |
| `Configuration.Triggers` | array of string |  | The list of keywords, firing webhook event for this Conversation. |
| `Configuration.FlowSid` | string |  | The studio flow SID, where the webhook should be sent to. |
| `Configuration.ReplayAfter` | integer |  | The message index for which and it's successors the webhook will be replayed. Not set by default |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_conversation.service_conversation_scoped_webhook` |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `FetchServiceConversationScopedWebhook`

Fetch the configuration of a conversation-scoped webhook

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_scoped_webhook` |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `UpdateServiceConversationScopedWebhook`

Update an existing conversation-scoped webhook

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration.Url` | string |  | The absolute url the webhook request should be sent to. |
| `Configuration.Method` | `service_conversation_scoped_webhook_enum_method` |  |  |
| `Configuration.Filters` | array of string |  | The list of events, firing webhook event for this Conversation. |
| `Configuration.Triggers` | array of string |  | The list of keywords, firing webhook event for this Conversation. |
| `Configuration.FlowSid` | string |  | The studio flow SID, where the webhook should be sent to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_scoped_webhook` |

## DELETE /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Webhooks/{Sid}

operationId: `DeleteServiceConversationScopedWebhook`

Remove an existing webhook scoped to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Configuration/Webhooks

operationId: `FetchServiceWebhookConfiguration`

Fetch a specific service webhook configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration.service_webhook_configuration` |

## POST /v1/Services/{ChatServiceSid}/Configuration/Webhooks

operationId: `UpdateServiceWebhookConfiguration`

Update a specific Webhook.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PreWebhookUrl` | string (uri) |  | The absolute url the pre-event webhook request should be sent to. |
| `PostWebhookUrl` | string (uri) |  | The absolute url the post-event webhook request should be sent to. |
| `Filters` | array of string |  | The list of events that your configured webhook targets will receive. Events not configured here will not fire. Possible values are `onParticipantAdd`, `onParticipantAdded`, `onDeliveryUpdated`, `onConversationUpdated`, `onConversationRemove`, `onParticipantRemove`, `onConversationUpdate`, `onMessageAdd`, `onMessageRemoved`, `onParticipantUpdated`, `onConversationAdded`, `onMessageAdded`, `onConversationAdd`, `onConversationRemoved`, `onParticipantUpdate`, `onMessageRemove`, `onMessageUpdated`, `onParticipantRemoved`, `onMessageUpdate` or `onConversationStateUpdated`. |
| `Method` | string |  | The HTTP method to be used when sending a webhook request. One of `GET` or `POST`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration.service_webhook_configuration` |
