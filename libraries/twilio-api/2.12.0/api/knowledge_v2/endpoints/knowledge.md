# Twilio Knowledge API 1.0 — Knowledge

## GET /v2/KnowledgeBases/{kbId}/Knowledge

operationId: `ListKnowledge`

List Knowledge Sources

Retrieve a paginated list of all knowledge sources for a specific knowledge base.  Knowledge sources represent
unstructured data sources such as documents,  websites, or text content that can be used for context and information
retrieval.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `page` | query | integer |  | The page index. This value is simply for client state. |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v2/KnowledgeBases/{kbId}/Knowledge

operationId: `CreateKnowledge`

Create Knowledge Source

Create a new knowledge source from various data sources such as web content,  files, or raw text. The
knowledge source will be processed and indexed to enable semantic search and retrieval.

## Best practices

To maximize the effectiveness of Knowledge, consider the following best practices:

**Assess and optimize content:** Regularly evaluate your existing Knowledge sources for accuracy, relevance, and coverage.
Identify any gaps or outdated information that could hinder the Assistant's performance.

**Simplify and structure content:** Ensure that the content is clear and concise. Use headings, bullet points, and metadata to make information straightforward
to navigate for both the AI Assistant and your users.

**Prioritize high-impact content:** Focus on updating and
maintaining content that is frequently accessed or critical to customer interactions. Consider using analytics to
determine which Knowledge entries are most valuable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |

Request body (application/json): `KnowledgeCore`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `Knowledge` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v2/KnowledgeBases/{kbId}/Search

operationId: `CreateKnowledgeSearch`

Search Knowledge Chunks

Perform semantic search across knowledge sources within a knowledge base to find the most relevant content
chunks based on a natural language query.  Returns ranked chunks with similarity scores, allowing you to retrieve
contextually relevant information for AI applications, chatbots, or  information retrieval systems. You can filter
results by specific knowledge sources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |

Request body (application/json): `KnowledgeSearch`

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v2/KnowledgeBases/{kbId}/Knowledge/{knowledgeId}

operationId: `FetchKnowledge`

Retrieve Knowledge Source

Fetch detailed information about a specific knowledge source by its ID.  This returns the complete knowledge
source object including  processing status, source details, and configuration information.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `knowledgeId` | path | string | yes | A unique Knowledge resource ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `Knowledge` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v2/KnowledgeBases/{kbId}/Knowledge/{knowledgeId}

operationId: `UpdateKnowledge`

Update Knowledge Source

Partially update mutable fields of an existing knowledge source such as name, description, tags, or source-specific
configuration. Only the fields provided in the request body will be updated. Some changes (e.g., KnowledgeSourceTypes)
may trigger asynchronous reprocessing of the underlying content. Fields omitted from the request remain unchanged.
Immutable fields (id, type, status, url, createdAt, updatedAt) cannot be modified directly.

## Refresh ##

To request reprocessing without changing fields, pass the query parameter `refresh=true`. When `refresh=true` is provided,
the server will re-queue processing for this knowledge resource (transitioning the persisted status to `QUEUED`) and
return 202 Accepted. This query parameter is idempotent while the resource is already QUEUED or PROCESSING.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `knowledgeId` | path | string | yes | A unique Knowledge resource ID using Twilio Type ID (TTID) format |
| `refresh` | query | boolean |  | When true, re-queues processing for this knowledge resource. Idempotent while the resource is already QUEUED or PROCESSING. |

Request body (application/json): `KnowledgeCore`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `Knowledge` |
| 202 | Knowledge update accepted and is being processed. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v2/KnowledgeBases/{kbId}/Knowledge/{knowledgeId}

operationId: `DeleteKnowledge`

Delete Knowledge Source

Permanently delete knowledge source and all its associated data, including  processed chunks and embeddings. This action cannot be undone. The knowledge  resource will no longer be available for search or retrieval operations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `knowledgeId` | path | string | yes | A unique Knowledge resource ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v2/KnowledgeBases/{kbId}/Knowledge/{knowledgeId}/Chunks

operationId: `ListKnowledgeChunks`

List Knowledge Chunks

Retrieve a paginated list of all processed content chunks from a specific knowledge source.  Chunks are smaller segments of content that have been extracted and processed from the original  knowledge source. Each chunk contains content text and associated metadata that can be used  for semantic search and retrieval operations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `kbId` | path | string | yes | A unique Knowledge Base ID using Twilio Type ID (TTID) format |
| `knowledgeId` | path | string | yes | A unique Knowledge resource ID using Twilio Type ID (TTID) format |
| `pageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `pageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
