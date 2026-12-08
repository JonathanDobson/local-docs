# Twilio - Conversations 1.0.0 — ConversationsV1DeliveryReceipt

## GET /v1/Conversations/{ConversationSid}/Messages/{MessageSid}/Receipts/{Sid}

operationId: `FetchConversationMessageReceipt`

Fetch the delivery and read receipts of the conversation message

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `MessageSid` | path | string | yes | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.conversation.conversation_message.conversation_message_receipt` |

## GET /v1/Conversations/{ConversationSid}/Messages/{MessageSid}/Receipts

operationId: `ListConversationMessageReceipt`

Retrieve a list of all delivery and read receipts of the conversation message

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `MessageSid` | path | string | yes | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages/{MessageSid}/Receipts/{Sid}

operationId: `FetchServiceConversationMessageReceipt`

Fetch the delivery and read receipts of the conversation message

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Message resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `MessageSid` | path | string | yes | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_conversation.service_conversation_message.service_conversation_message_receipt` |

## GET /v1/Services/{ChatServiceSid}/Conversations/{ConversationSid}/Messages/{MessageSid}/Receipts

operationId: `ListServiceConversationMessageReceipt`

Retrieve a list of all delivery and read receipts of the conversation message

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Message resource is associated with. |
| `ConversationSid` | path | string | yes | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `MessageSid` | path | string | yes | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
