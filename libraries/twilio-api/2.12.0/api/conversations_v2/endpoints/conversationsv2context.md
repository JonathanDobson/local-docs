# Conversation Orchestrator 2.0.0 — ConversationsV2Context

## GET /v2/Conversations/{conversationId}/Contexts

operationId: `ListContextByConversation`

List Contexts

Retrieve a list of Contexts in a Conversation, newest first by default. Use `order=ASC` to list the oldest Contexts first.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationId` | path | string | yes |  |
| `order` | query | string enum: DESC, ASC |  | Sort order by creation time: `DESC` (newest first) or `ASC` (oldest first). Ignored when `pageToken` is set; the page continues in the order of the request that issued it. |
| `pageSize` | query | integer |  | Maximum number of items to return |
| `pageToken` | query | string |  | Page token for pagination. Pages continue in the order of the request that issued the token. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## POST /v2/Conversations/{conversationId}/Contexts

operationId: `CreateContextInConversation`

Create Context

Create a Context in a Conversation. Contexts are immutable: they can be created or deleted, but not updated.

`data` accepts any JSON object, with no schema enforcement, and is limited to 32 KB serialized.
A Conversation can hold at most 500 Contexts.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationId` | path | string | yes |  |
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `data` | object | yes | Any JSON object, with no schema enforcement. Limited to 32 KB serialized. Clients interpret their own data. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/Conversations/{conversationId}/Contexts/{contextId}

operationId: `FetchContext`

Fetch Context

Retrieve a Context.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationId` | path | string | yes |  |
| `contextId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## DELETE /v2/Conversations/{conversationId}/Contexts/{contextId}

operationId: `DeleteContext`

Delete Context

Delete a Context.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationId` | path | string | yes |  |
| `contextId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
