# Conversation Orchestrator 2.0.0 — ConversationsV2Participant

## GET /v2/Conversations/{ConversationId}/Participants

operationId: `ListParticipantByConversation`

List Participants

Retrieve a list of Participants in a Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |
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

## POST /v2/Conversations/{ConversationId}/Participants

operationId: `CreateParticipantInConversation`

Create Participant

Create a Participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `type` | string enum: HUMAN_AGENT, CUSTOMER, AI_AGENT, AGENT, UNKNOWN |  | Type of Participant in the Conversation. |
| `profileId` | string |  |  |
| `addresses` | array of object | yes |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/Conversations/{ConversationId}/Participants/{id}

operationId: `FetchParticipant`

Fetch Participant

Retrieve a Participant.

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

## PUT /v2/Conversations/{ConversationId}/Participants/{id}

operationId: `UpdateParticipantInConversation`

Update a Participant

Update an existing Participant

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |
| `id` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `type` | string enum: HUMAN_AGENT, CUSTOMER, AI_AGENT, AGENT, UNKNOWN |  | Type of Participant in the Conversation. |
| `profileId` | string |  |  |
| `addresses` | array of object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
