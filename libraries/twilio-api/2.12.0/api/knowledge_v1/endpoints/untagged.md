# Twilio - Knowledge 1.0.0 — untagged

## GET /v1/Knowledge

operationId: `ListKnowledge`

List all knowledge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `Tags` | query | string |  | Json array of tag and value pairs for tag filtering. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Knowledge

operationId: `CreateKnowledge`

Create knowledge

Request body (application/json): `knowledge.v1.service.create_knowledge_request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `knowledge.v1.service.knowledge` |

## GET /v1/Knowledge/{id}

operationId: `FetchKnowledge`

Get knowledge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `knowledge.v1.service.knowledge` |

## PUT /v1/Knowledge/{id}

operationId: `UpdateKnowledge`

Update knowledge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

Request body (application/json): `knowledge.v1.service.update_knowledge_request`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `knowledge.v1.service.knowledge` |

## DELETE /v1/Knowledge/{id}

operationId: `DeleteKnowledge`

Delete knowledge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | the Knowledge ID. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |

## GET /v1/Knowledge/{id}/Status

operationId: `FetchKnowledgeStatus`

Get knowledge status

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | the Knowledge ID. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `knowledge.v1.service.knowledge_status` |

## GET /v1/Knowledge/{id}/Chunks

operationId: `ListKnowledgeChunks`

List knowledge chunks

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The knowledge ID. |
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
