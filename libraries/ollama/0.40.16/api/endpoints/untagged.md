# Ollama API 0.1.0 — untagged

## POST /v1/systemone

operationId: `systemone`

Answer typed questions

Answer choice, yes/no, and scoring questions with a System One model, locally or in Ollama's cloud. Requires Ollama v0.35.0 or later, or v0.40.5 or later for cloud models. See the [decision guide](/capabilities/decision) for examples.

Request body (application/json): `SystemOneRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Answers and token usage for all questions. Example probabilities and confidence are rounded to four decimal places; results and usage can vary with the model and server configuration. | `SystemOneResponse` |
| 400 | Invalid request, unsupported model or runner, or a rendered prompt that exceeds the loaded context or a cloud model's token limit. | `ErrorResponse` |
| 401 | A cloud model was requested without signing in, or with an invalid API key. Through a local server, the response includes a `signin_url`. | `ErrorResponse` |
| 402 | The cloud model isn't included in the Free plan. Add usage credits or upgrade. Also returned when a payment fails. | `ErrorResponse` |
| 404 | Model not found. Download a local model before making a request. | `ErrorResponse` |
| 413 | Local text and schema exceed 64 KiB or the request exceeds 32 MiB, or a cloud request exceeds 13 MiB or the model's context window. | `ErrorResponse` |
| 500 | Model loading, rendering, or scoring failed. | `ErrorResponse` |

## POST /api/generate

operationId: `generate`

Generate a response

Generates a response for the provided prompt

Request body (application/json): `GenerateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Generation responses | `GenerateResponse`, `GenerateStreamEvent` |

## POST /api/chat

operationId: `chat`

Generate a chat message

Generate the next chat message in a conversation between a user and an assistant.

Request body (application/json): `ChatRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Chat response | `ChatResponse`, `ChatStreamEvent` |

## POST /api/embed

operationId: `embed`

Generate embeddings

Creates vector embeddings representing the input text

Request body (application/json): `EmbedRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Vector embeddings for the input text | `EmbedResponse` |

## GET /api/tags

operationId: `list`

List models

Fetch a list of models and their details

| Response | Description | Body |
|---|---|---|
| 200 | List available models | `ListResponse` |

## GET /api/ps

operationId: `ps`

List running models

Retrieve a list of models that are currently running

| Response | Description | Body |
|---|---|---|
| 200 | Models currently loaded into memory | `PsResponse` |

## POST /api/show

operationId: `show`

Show model details

Request body (application/json): `ShowRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Model information | `ShowResponse` |

## POST /api/create

operationId: `create`

Create a model

Request body (application/json): `CreateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Stream of create status updates | `StatusResponse`, `StatusEvent` |

## POST /api/blobs/{digest}

operationId: `createBlob`

Push a blob

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `digest` | path | string | yes | SHA256 digest identifier, prefixed with `sha256:` |

Request body (application/octet-stream): string (binary)

| Response | Description | Body |
|---|---|---|
| 200 | Blob already exists |  |
| 201 | Blob created |  |
| 400 | Invalid digest or blob content | `ErrorResponse` |
| 500 | Failed to write blob | `ErrorResponse` |

## HEAD /api/blobs/{digest}

operationId: `headBlob`

Check if a blob exists

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `digest` | path | string | yes | SHA256 digest identifier, prefixed with `sha256:` |

| Response | Description | Body |
|---|---|---|
| 200 | Blob exists |  |
| 400 | Invalid digest | `ErrorResponse` |
| 404 | Blob not found | `ErrorResponse` |
| 500 | Failed to inspect blob | `ErrorResponse` |

## POST /api/copy

operationId: `copy`

Copy a model

Request body (application/json): `CopyRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Model successfully copied | `StatusResponse` |
| 400 | Model could not be copied | `ErrorResponse` |
| 404 | Source model not found | `ErrorResponse` |

## POST /api/pull

operationId: `pull`

Pull a model

Request body (application/json): `PullRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Pull status updates. | `StatusResponse`, `StatusEvent` |

## POST /api/push

operationId: `push`

Push a model

Request body (application/json): `PushRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Push status updates. | `StatusResponse`, `StatusEvent` |

## DELETE /api/delete

operationId: `delete`

Delete a model

Request body (application/json): `DeleteRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Model successfully deleted |  |

## GET /api/version

operationId: `version`

Get version

Retrieve the version of the Ollama

| Response | Description | Body |
|---|---|---|
| 200 | Version information | `VersionResponse` |

## GET /api/usage

operationId: `usage`

Cloud usage

Usage statistics for cloud inference, web search, and web fetch.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `range` | query | string enum: 24h, 7d, 30d |  | Completed UTC hours or days to include, plus the current partial hour or day. |
| `scope` | query | string enum: self, team |  | Your requests, or your team's requests. Team scope requires being a team admin. |
| `group_by` | query | string enum: model |  | How to group usage within totals and buckets. Supported values: model. |

| Response | Description | Body |
|---|---|---|
| 200 | Usage for the selected range and scope. | `UsageResponse` |
| 400 | Invalid query parameters. | `ErrorResponse` |
| 401 | Invalid credentials. | `ErrorResponse` |
| 403 | Account suspended or team scope requested without team admin access. | `ErrorResponse` |
| 429 | Too many requests. | `ErrorResponse` |
| 503 | Usage reporting is temporarily unavailable. | `ErrorResponse` |

## GET /api/balance

operationId: `balance`

Balance

Check your remaining usage credits.

| Response | Description | Body |
|---|---|---|
| 200 | Current included and purchased balances. | `BalanceResponse` |
| 400 | Invalid query parameters. | `ErrorResponse` |
| 401 | Invalid credentials. | `ErrorResponse` |
| 403 | Account suspended. | `ErrorResponse` |
| 429 | Too many requests. | `ErrorResponse` |
| 503 | Balance reporting is temporarily unavailable. | `ErrorResponse` |
