# Twilio Conversational Intelligence API v3 — Conversations

## GET /v3/Conversations

operationId: `ListConversations`

Retrieve a list of Conversations

Retrieve a list of Conversations processed by an Intelligence Configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |
| `createdAtBefore` | query | string (date-time) |  | Filter by Conversations created before this timestamp. The maximum allowed time range between `createdAtBefore` and `createdAtAfter` is 31 days. |
| `createdAtAfter` | query | string (date-time) |  | Filter by Conversations created after this timestamp. The maximum allowed time range between `createdAtBefore` and `createdAtAfter` is 31 days. |
| `status` | query | string enum: ACTIVE, INACTIVE, CLOSED |  | Filter by Conversation status. |
| `channelId` | query | string |  | Filters Conversations by the underlying channel resource ID, such as a Call ID or Message ID. |
| `channels` | query | array of string enum: VOICE, SMS, RCS, EMAIL, WHATSAPP, CHAT, API, SYSTEM |  | Filters Conversations that include one or more of the specified communication channels (`OR` match). |
| `conversationConfigurationId` | query | string |  | The configuration `id` used to generate the Conversation. |
| `intelligenceConfigurationIds` | query | array of string |  | Filters Conversations activated by one or more of the specified Intelligence Configuration IDs (`OR` match). |
| `operatorIds` | query | array of string |  | Filters Conversations to those where at least one of the specified Language Operators was executed (`OR` match). |

| Response | Description | Body |
|---|---|---|
| 200 | An array of Conversations. | object |
| 400 | Bad request | object |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/Conversations/{id}

operationId: `FetchConversation`

Retrieve a Conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier of the conversation. |

| Response | Description | Body |
|---|---|---|
| 200 | Conversation object. | object |
| 400 | Bad request | object |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
