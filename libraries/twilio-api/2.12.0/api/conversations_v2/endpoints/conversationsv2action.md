# Conversation Orchestrator 2.0.0 — ConversationsV2Action

## POST /v2/Conversations/{ConversationId}/Actions

operationId: `CreateConversationAction`

Create an Action

Creates an Action within a Conversation. Currently supports SEND_MESSAGE,
which sends a message to recipients via the configured channel.

Returns 202 Accepted with the Action in PENDING status. Poll
`GET /v2/Conversations/{ConversationId}/Actions/{ActionId}` to check completion.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |

Request body (application/json): oneOf(object)

| Response | Description | Body |
|---|---|---|
| 202 | Action accepted. Returns the Action in PENDING status. | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/Conversations/{ConversationId}/Actions/{ActionId}

operationId: `FetchConversationAction`

Get Action Status

Retrieve the current status of an Action.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConversationId` | path | string | yes |  |
| `ActionId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Action status. | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
