# Twilio Knowledge API 1.0 — KnowledgeBases

## GET /v2/ControlPlane/KnowledgeBases

operationId: `ListKnowledgeBases`

List Knowledge Bases

Get a list of knowledge bases for the Twilio account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 100. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | Knowledge Bases retrieved successfully | `KnowledgeBaseList` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v2/ControlPlane/KnowledgeBases

operationId: `CreateKnowledgeBase`

Create a Knowledge Base

Create a new Knowledge Base for the Twilio account. Accounts can have multiple knowledge bases. Each knowledge base can contain multiple knowledge resources such as documents, websites, or text content that can be used for context and information retrieval.

Request body (application/json): `KnowledgeBaseCore`

| Response | Description | Body |
|---|---|---|
| 202 | Knowledge Base creation request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v2/ControlPlane/KnowledgeBases/{kbId}

operationId: `FetchKnowledgeBase`

Retrieve a Knowledge Base

Retrieve the details of a specific Knowledge Base by its unique ID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 200 | Knowledge Base details retrieved successfully | `KnowledgeBase` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v2/ControlPlane/KnowledgeBases/{kbId}

operationId: `UpdateKnowledgeBase`

Update a Knowledge Base

Partially update a Knowledge Base. Only the fields provided in the request body will be updated.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `If-Match` | header | string |  | Allows for optimistic concurrency control by making the request conditional. Server will only act if the resource's current Entity Tag (ETag) matches the one provided, preventing accidental overwrites. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string |  | Provides a unique and addressable name to be assigned to this Knowledge Base. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |

| Response | Description | Body |
|---|---|---|
| 202 | Knowledge Base update request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v2/ControlPlane/KnowledgeBases/{kbId}

operationId: `DeleteKnowledgeBase`

Delete a Knowledge Base

Delete a Knowledge Base and all associated knowledge resources. This action cannot be undone.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 202 | Knowledge Base deletion request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
