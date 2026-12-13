# Twilio - Conversations 1.0.0 — ConversationsV1Message

## GET /v1/Conversations/{ConversationSid}/Messages

operationId: `ListConversationMessage`

Retrieve a list of all messages in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for messages. |
| `Order` | query | `conversation_message_enum_order_type` |  | The sort order of the returned messages. Can be: `asc` (ascending) or `desc` (descending), with `asc` as the default. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Conversations/{ConversationSid}/Messages

operationId: `CreateConversationMessage`

Add a new message to the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `Body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `Attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MediaSid` | string |  | The Media SID to be attached to the new Message. |
| `ContentSid` | string |  | The unique ID of the multi-channel [Rich Content](https://www.twilio.com/docs/content) template, required for template-generated messages. **Note** that if this field is set, `Body` and `MediaSid` parameters are ignored. |
| `ContentVariables` | string |  | A structurally valid JSON string that contains values to resolve Rich Content template variables. |
| `Subject` | string |  | The subject of the message, can be up to 256 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.conversation.conversation_message` |

## GET /v1/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `FetchConversationMessage`

Fetch a message from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_message` |

## POST /v1/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `UpdateConversationMessage`

Update an existing message in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `Body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `Attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `Subject` | string |  | The subject of the message, can be up to 256 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_message` |

## DELETE /v1/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `DeleteConversationMessage`

Remove a message from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages

operationId: `ListServiceConversationMessage`

Retrieve a list of all messages in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for messages. |
| `Order` | query | `service_conversation_message_enum_order_type` |  | The sort order of the returned messages. Can be: `asc` (ascending) or `desc` (descending), with `asc` as the default. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages

operationId: `CreateServiceConversationMessage`

Add a new message to the conversation in a specific service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `Body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `Attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `MediaSid` | string |  | The Media SID to be attached to the new Message. |
| `ContentSid` | string |  | The unique ID of the multi-channel [Rich Content](https://www.twilio.com/docs/content) template, required for template-generated messages. **Note** that if this field is set, `Body` and `MediaSid` parameters are ignored. |
| `ContentVariables` | string |  | A structurally valid JSON string that contains values to resolve Rich Content template variables. |
| `Subject` | string |  | The subject of the message, can be up to 256 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service.service_conversation.service_conversation_message` |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `FetchServiceConversationMessage`

Fetch a message from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_message` |

## POST /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `UpdateServiceConversationMessage`

Update an existing message in the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `Body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `DateCreated` | string (date-time) |  | The date that this resource was created. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `DateUpdated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. If you set this parameter, Twilio ignores any milliseconds in the timestamp. |
| `Attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `Subject` | string |  | The subject of the message, can be up to 256 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_message` |

## DELETE /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages/{Sid}

operationId: `DeleteServiceConversationMessage`

Remove a message from the conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |
| `X-Twilio-Webhook-Enabled` | header | `service_conversation_message_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
