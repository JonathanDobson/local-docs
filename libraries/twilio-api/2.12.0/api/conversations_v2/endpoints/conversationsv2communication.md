# Conversation Orchestrator 2.0.0 — ConversationsV2Communication

## GET /v2/Conversations/{ConversationId}/Communications

operationId: `ListCommunicationByConversation`

List Communications

Retrieve a list of Communications in a Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |
| `channelId` | query | string |  | Resource identifier to filter communications |
| `pageSize` | query | integer |  | Maximum number of items to return |
| `pageToken` | query | string |  | Page token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## POST /v2/Conversations/{ConversationId}/Communications

operationId: `CreateCommunicationInConversation`

Create Communication

Create a Communication.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `author` | object | yes |  |
| `content` | oneOf(object, object) | yes | The content of the Communication. |
| `channelId` | string |  |  |
| `resourceId` | string |  | External resource identifier for this Communication (e.g. MessageSid for SMS/RCS/WhatsApp, TranscriptionSid + MessageIndex for Voice). If a Communication with the same resourceId already exists in the Conversation, it is updated instead of a new one being created. |
| `recipients` | array of object | yes |  |
| `occurredAt` | string (date-time) |  | Timestamp when this Communication occurred. If omitted, the server uses the current time. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/Conversations/{ConversationId}/Communications/{id}

operationId: `FetchCommunication`

Fetch Communication

Retrieve a Communication.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |
| `id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
