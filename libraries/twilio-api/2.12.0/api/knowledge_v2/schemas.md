# Twilio Knowledge API 1.0 — schemas

## ChunkProvenanceFields

Structural and provenance fields shared across chunk representations for chunks sourced from different knowledge source types.
These fields provide context about the origin of each chunk, such as its position within the source document, the title of the document it was extracted from, and the URL (for web sources) or page number (for PDF sources).
Fields that are not applicable for a given source type are null.

| Field | Type | Required | Description |
|---|---|---|---|
| `chunkIndex` | integer |  | 0-based position of this chunk within its source document for a single ingestion run. |
| `documentTitle` | string |  | Human-readable title of the source document. Web: HTML <title> from the crawled page. File: filename from Unstructured metadata. Text: knowledge name from the knowledge source. |
| `documentUrl` | string (uri) |  | Specific page URL this chunk was crawled from. Web sources only; null for File and Text sources. |
| `documentNumber` | integer |  | Physical page number (1-based). PDF sources only; omitted for all other source types. |

## FileSourceDetails

Configuration details for file based knowledge sources. Supported file formats (extension → MIME type):
  .csv → text/csv
  .md → text/markdown
  .pdf → application/pdf
  .tsv → text/tab-separated-values
  .txt → text/plain
Maximum file size: 16MB (16 * 1024 * 1024 bytes).

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: File | yes | File based knowledge sources |
| `fileName` | string | yes | Name of the file to be uploaded |
| `fileSize` | integer | yes | Expected size of the file in bytes |
| `mimeType` | `SupportedFileMimeType` | yes |  |
| `importUrl` | string (uri) |  | Presigned S3 URL for file upload (when status is SCHEDULED). Use PUT method to upload the file to this URL when status is SCHEDULED. |
| `uploadExpiration` | string (date-time) |  | Expiration time of the presigned upload URL in ISO 8601 format (only present when status is SCHEDULED) |

## Knowledge

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The name of the knowledge source. |
| `description` | string |  | A detailed description of the knowledge source and when to use it. This helps provide context about the content and its intended purpose. |
| `source` | `KnowledgeSourceTypes` |  |  |
| `id` | `KnowledgeId` | yes |  |
| `status` | string enum: SCHEDULED, QUEUED, PROCESSING, COMPLETED, FAILED | yes | The status of processing the knowledge source ('SCHEDULED', 'QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED'). |
| `createdAt` | string (date-time) | yes | The date and time in GMT when the Knowledge was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `updatedAt` | string (date-time) | yes | The date and time in GMT when the Knowledge was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## KnowledgeBase

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Knowledge Base. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |
| `id` | string | yes | The unique identifier for the Knowledge Base |
| `status` | string enum: QUEUED, PROVISIONING, ACTIVE, FAILED, DELETING | yes | The provisioning status of the Knowledge Base |
| `createdAt` | string (date-time) | yes | The ISO 8601 timestamp when the Knowledge Base was created. |
| `updatedAt` | string (date-time) | yes | The ISO 8601 timestamp when the Knowledge Base was last updated. |
| `version` | integer | yes | The current version number of the Knowledge Base. Incremented on each successful mutable update. |

## KnowledgeBaseCore

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Knowledge Base. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |

## KnowledgeBaseList

| Field | Type | Required | Description |
|---|---|---|---|
| `knowledgeBases` | array of `KnowledgeBase` |  | List of Knowledge Bases associated with the Twilio account. |
| `meta` | `Meta` |  |  |

## KnowledgeChunk

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string |  | The chunk content. |
| `createdAt` | string (date-time) |  | The date and time in GMT when the Chunk was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `chunkIndex` | integer |  | 0-based position of this chunk within its source document for a single ingestion run. |
| `documentTitle` | string |  | Human-readable title of the source document. Web: HTML <title> from the crawled page. File: filename from Unstructured metadata. Text: knowledge name from the knowledge source. |
| `documentUrl` | string (uri) |  | Specific page URL this chunk was crawled from. Web sources only; null for File and Text sources. |
| `documentNumber` | integer |  | Physical page number (1-based). PDF sources only; omitted for all other source types. |

## KnowledgeChunkResult

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string |  | The chunk content. |
| `createdAt` | string (date-time) |  | The date and time in GMT when the Chunk was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `chunkIndex` | integer |  | 0-based position of this chunk within its source document for a single ingestion run. |
| `documentTitle` | string |  | Human-readable title of the source document. Web: HTML <title> from the crawled page. File: filename from Unstructured metadata. Text: knowledge name from the knowledge source. |
| `documentUrl` | string (uri) |  | Specific page URL this chunk was crawled from. Web sources only; null for File and Text sources. |
| `documentNumber` | integer |  | Physical page number (1-based). PDF sources only; omitted for all other source types. |
| `score` | number (float) |  | The score associated with the chunk. |
| `knowledgeId` | `KnowledgeId` |  |  |

## KnowledgeCore

Core properties for knowledge source that can be set at creation time. Regularly update and organize your
Knowledge sources to ensure it contains the most accurate and relevant information. This includes adding new entries,
updating existing ones, and removing outdated content.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The name of the knowledge source. |
| `description` | string |  | A detailed description of the knowledge source and when to use it. This helps provide context about the content and its intended purpose. |
| `source` | `KnowledgeSourceTypes` |  |  |

## KnowledgeErrorGroup

Groups error instances by error type/title.

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string | yes | The error type or reason (e.g., "404 Not Found", "500 Internal Server Error"). |
| `instances` | array of `KnowledgeErrorInstance` | yes | Array of error instances for this error title. Required when an error group is present. |

## KnowledgeErrorInstance

Represents a single error instance for a specific URL or resource.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes | A URI reference identifying the problem type, resolving to human-readable documentation (e.g., https://www.twilio.com/docs/api/errors/420018). |
| `code` | integer | yes | Twilio-specific numeric error code for programmatic handling. |
| `instance` | string | yes | The specific URL or resource that caused the error. |
| `detail` | string |  | Detailed explanation of the error. |

## KnowledgeId

The unique identifier of knowledge source.

Type: string

## KnowledgeMeta

Pagination metadata for list operations

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  | The number of items returned in this page of results. |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## KnowledgeSearch

Request payload for performing semantic search across knowledge sources within the knowledge base..  Allows
querying with natural language text and filtering by specific knowledge  sources to find the most relevant content
chunks.

| Field | Type | Required | Description |
|---|---|---|---|
| `query` | string | yes | The query to search the knowledge source. |
| `top` | integer | yes | The top K results to return. |
| `knowledgeIds` | array of `KnowledgeId` |  | The list of knowledge IDs to search. |

## KnowledgeSourceTypes

Details specific to the knowledge source type. Each knowledge source type has  its own set of configuration
parameters and source specific properties.

Type: oneOf(`TextSourceDetails`, `WebSourceDetails`, `FileSourceDetails`)

## Meta

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  | The number of items returned in this page of results. |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## OperationResult

Operation-specific output. Present when status is COMPLETED.

Type: oneOf(`OperationResultResourceId`)

## OperationResultResourceId

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The identifier of the created or affected resource. |
| `type` | string enum: RESOURCE_ID | yes |  |

## OperationStatus

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string | yes | The unique identifier for this operation. |
| `status` | string enum: PENDING, RUNNING, CANCELLED, COMPLETED, FAILED | yes | The current status of the operation. |
| `createdAt` | string (date-time) | yes | When the operation was created. |
| `statusUrl` | string (uri) |  | URI to check operation status. |
| `completedAt` | string (date-time) |  | When the operation completed or failed. |
| `result` | `OperationResult` |  |  |
| `error` | object |  |  |
| `resultUrl` | string (uri) |  | URL to fetch the resulting resource. |

## SupportedFileMimeType

Supported MIME types for knowledge file imports. Maximum file size for any file is 16MB (16 * 1024 * 1024 bytes). Extensions → MIME:
  .csv → text/csv
  .md → text/markdown
  .pdf → application/pdf
  .tsv → text/tab-separated-values
  .txt → text/plain

Type: string enum: text/csv, text/markdown, application/pdf, text/tab-separated-values, text/plain

## TextSourceDetails

Configuration details for raw text knowledge sources

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: Text | yes | Raw text knowledge sources |
| `content` | string | yes | The raw text content to be processed |

## TwilioError

A generic error object communicating client and server side API errors.

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  | The Twilio error code. |
| `message` | string |  | A human readable message describing the error. |
| `more_info` | string |  | A URL to a [Twilio error directory](https://www.twilio.com/docs/api/errors) page with more information about the error code. |
| `status` | integer (int32) |  | The HTTP status code for the error. |

## WebSourceDetails

Configuration details for web based knowledge sources

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: Web | yes | Web based knowledge sources |
| `url` | string (uri) | yes | The URL to crawl for web content |
| `crawlDepth` | integer |  | The maximum depth to crawl from the source URL |
| `crawlPeriod` | string enum: WEEKLY, BIWEEKLY, MONTHLY, NEVER |  | Frequency of re-crawling the website for updated content |
| `errors` | array of `KnowledgeErrorGroup` |  | Processing errors encountered during web crawling, grouped by title. Array of error groups, where each group has a title and list of error instances. Only present when crawl errors occurred. |

