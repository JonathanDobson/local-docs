# Twilio - Conversations 1.0.0 — ConversationsV1UserConversation

## GET /v1/Services/{ChatServiceSid}/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `FetchServiceUserConversation`

Fetch a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_user.service_user_conversation` |

## POST /v1/Services/{ChatServiceSid}/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `UpdateServiceUserConversation`

Update a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NotificationLevel` | `service_user_conversation_enum_notification_level` |  |  |
| `LastReadTimestamp` | string (date-time) |  | The date of the last message read in conversation by the user, given in ISO 8601 format. |
| `LastReadMessageIndex` | integer |  | The index of the last Message in the Conversation that the Participant has read. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_user.service_user_conversation` |

## DELETE /v1/Services/{ChatServiceSid}/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `DeleteServiceUserConversation`

Delete a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ChatServiceSid}/Users/{UserSid}/Conversations

operationId: `ListServiceUserConversation`

Retrieve a list of all User Conversations for the User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Conversation resource is associated with. |
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `FetchUserConversation`

Fetch a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.user.user_conversation` |

## POST /v1/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `UpdateUserConversation`

Update a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `NotificationLevel` | `user_conversation_enum_notification_level` |  |  |
| `LastReadTimestamp` | string (date-time) |  | The date of the last message read in conversation by the user, given in ISO 8601 format. |
| `LastReadMessageIndex` | integer |  | The index of the last Message in the Conversation that the Participant has read. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.user.user_conversation` |

## DELETE /v1/Users/{UserSid}/Conversations/{ConversationSid}

operationId: `DeleteUserConversation`

Delete a specific User Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `ConversationSid` | path | string | yes | The unique SID identifier of the Conversation. This value can be either the `sid` or the `unique_name` of the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Users/{UserSid}/Conversations

operationId: `ListUserConversation`

Retrieve a list of all User Conversations for the User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `UserSid` | path | string | yes | The unique SID identifier of the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). This value can be either the `sid` or the `identity` of the User resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
