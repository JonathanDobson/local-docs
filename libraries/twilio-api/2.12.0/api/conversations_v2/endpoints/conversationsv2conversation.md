# Conversation Orchestrator 2.0.0 — ConversationsV2Conversation

## GET /v2/Conversations

operationId: `ListConversationByAccount`

List Conversations

Retrieve a list of Conversations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `status` | query | array of string enum: ACTIVE, INACTIVE, CLOSED |  | Filters for specific statuses |
| `channelId` | query | string |  | The resource identifier (such as callSid or messageSid) to filter conversations. |
| `pageSize` | query | integer |  | Maximum number of items to return in a single response |
| `pageToken` | query | string |  | A URL-safe, base64-encoded token representing the page of results to return |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## POST /v2/Conversations

operationId: `CreateConversationWithConfig`

Create a new Conversation

Create a new conversation

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `configurationId` | string |  | The ID of an existing configuration. Omit it to define the configuration inline in `configuration`. |
| `name` | string |  | The name of the conversation. |
| `configuration` | object |  | Conversation configuration settings. Without `configurationId`, `conversationGroupingType` and `memoryStoreId` are required. With `configurationId`, these settings override the Configuration's own for this Conversation only. |
| `participants` | array of object |  | Optional list of Participants to create with the Conversation. |
| `metadata` | object |  | Optional customer-managed key-value metadata for this Conversation. Maximum 8 entries; keys up to 128 characters allowing alphanumeric characters, periods, underscores, and dashes; values up to 512 characters. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/Conversations/{id}

operationId: `FetchConversation`

Fetch Conversation

Retrieve a Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## PUT /v2/Conversations/{id}

operationId: `UpdateConversationById`

Update a Conversation

Update an existing conversation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The name of the Conversation. |
| `status` | string enum: ACTIVE, INACTIVE, CLOSED | yes | Lifecycle status of a Conversation. |
| `metadata` | object |  | Customer-managed key-value metadata for this Conversation. Maximum 8 entries; keys up to 128 characters allowing alphanumeric characters, periods, underscores, and dashes; values up to 512 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## PATCH /v2/Conversations/{id}

operationId: `PatchConversationById`

Partially Update a Conversation

Partially update the details of an existing Conversation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The name of the Conversation. |
| `status` | string enum: ACTIVE, INACTIVE, CLOSED |  | Lifecycle status of a Conversation. |
| `configuration` | object |  | Partial configuration update for an existing conversation. Only statusCallbacks can be modified. |
| `metadata` | object |  | Merge patch for customer-managed metadata (max 8 entries after merge). Provided keys are added or updated; keys set to null are removed; keys not mentioned are preserved. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## DELETE /v2/Conversations/{id}

operationId: `DeleteConversationAsync`

Delete a Conversation (async)

Asynchronously delete a conversation and all associated data.
Returns 202 Accepted with an Operation-Id for status tracking via GET /v2/ControlPlane/Operations/{operationId}.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

| Response | Description | Body |
|---|---|---|
| 202 | Operation accepted for asynchronous processing | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
