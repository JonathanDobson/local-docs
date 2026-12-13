# Twilio - Insights 1.1.0 — schemas

## CategoryCapacity

Slots consumed and remaining for the measure category. By default an
account can register up to 3 custom measures, so `consumed + remaining`
is the account's limit. Registering a new mapping when `remaining` is
`0` returns `403`.

| Field | Type | Required | Description |
|---|---|---|---|
| `consumed` | integer | yes | Number of custom field mapping slots already registered. |
| `remaining` | integer | yes | Number of custom field mapping slots still available. |

## ChatResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `chatId` | string | yes | The conversation's chat. Maps 1:1 to the AgentCore `runtimeSessionId`. |
| `token` | string | yes | Token the Chat SDK uses to subscribe to the chat's events. Scoped to this single `chatId` and **subscribe-only**. This is a credential. It must not be logged by any component on the path. |
| `ttlSeconds` | integer | yes | Seconds until `token` expires. |

## CustomFieldCapacity

Custom field mapping slot capacity for the account, by category. Only the
`measure` category is supported for now; the object is empty when custom
measures are not available for the account.

| Field | Type | Required | Description |
|---|---|---|---|
| `measure` | `CategoryCapacity` |  |  |

## CustomFieldMappingRequest

Registration payload for a single custom field. The mapping is created in
the account identified by the request's credentials.

| Field | Type | Required | Description |
|---|---|---|---|
| `category` | `MappingCategory` | yes |  |
| `name` | string | yes | Name of the custom field, used to reference it in Insights queries. Contains only letters, digits and `_`, and must not be empty. Must be unique within the account across every `sourceType`; registering an existing name returns `409`. Cannot be changed after registration. |
| `description` | string |  | Optional, free-text description of this custom field mapping, up to 150 characters. Display-only — not part of any uniqueness check. |
| `entityMetadata` | `EntityMetadata` | yes |  |

## CustomFieldMappingResponse

A registered custom field mapping.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | The unique identifier of the custom field mapping. |
| `category` | `MappingCategory` | yes |  |
| `name` | string | yes | Name of the custom field, unique within the account. |
| `description` | string |  | Optional, free-text description supplied at registration time. Display-only — not part of any uniqueness check. |
| `entityMetadata` | `EntityMetadata` | yes |  |
| `createdAt` | string (date-time) |  | When the mapping was registered. |
| `updatedAt` | string (date-time) |  | When the mapping was last modified via `PATCH`. Null until the first update. |

## CustomFieldMappingUpdateRequest

Partial update of a custom field mapping. Only properties present in the
body are changed; absent properties keep their current value. The body
must contain at least one change: an empty body is rejected with `400`.
Properties that cannot be updated (such as `name`, `category` or
`operatorId`) are rejected with `400` rather than ignored.

| Field | Type | Required | Description |
|---|---|---|---|
| `entityMetadata` | `EntityMetadataUpdate` |  |  |

## CustomFieldMappingsList

A page of custom field mappings registered for the account. The mappings
are under `items`, and `meta.key` is `items`.

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `CustomFieldMappingResponse` | yes |  |
| `meta` | `PaginationMeta` | yes |  |

## EntityMetadata

Identifies the entity that supplies this field's value. `sourceType`
selects the source, and the property named for that source carries its
details. Exactly that one source property must be present:

| `sourceType` | Required property |
|---|---|
| `INTELLIGENCE_OPERATOR` | `intelligenceOperator` |

A request whose `sourceType` doesn't match the source property it sends,
or that sends any other property, is rejected with `400`.

| Field | Type | Required | Description |
|---|---|---|---|
| `sourceType` | `SourceType` | yes |  |
| `intelligenceOperator` | `IntelligenceOperatorSource` |  |  |

## EntityMetadataUpdate

Updatable subset of `entityMetadata`. `sourceType` must equal the
mapping's current `sourceType` (it cannot be changed), and the property
named for that source carries the fields to update:

| `sourceType` | Update property | Updatable fields |
|---|---|---|
| `INTELLIGENCE_OPERATOR` | `intelligenceOperator` | `field` |

| Field | Type | Required | Description |
|---|---|---|---|
| `sourceType` | `SourceType` | yes |  |
| `intelligenceOperator` | `IntelligenceOperatorSourceUpdate` |  |  |

## InsightsMetadataResponse

Response containing metadata about available cubes, measures, and dimensions for a domain

| Field | Type | Required | Description |
|---|---|---|---|
| `domain` | string |  | The business domain name for which metadata is being provided |
| `cubes` | array of object |  | List of data cubes available in the domain, each containing measures and dimensions |

## InsightsQueryRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `domain` | string |  | The business domain to execute the query against |
| `properties` | object |  | Optional query properties. |
| `query` | `QueryDefinition` | yes |  |

## InsightsQueryResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `domain` | string |  | Indicates the business domain the query was executed against |
| `items` | array of object |  | Array of result objects containing the query results. Each object contains properties matching the requested measures and dimensions. |
| `meta` | `PaginationMeta` |  |  |

## IntelligenceOperatorSource

Details of a custom field whose value is read from a Conversational
Intelligence operator's output. The operator must:
- have an active version;
- have `outputFormat` `JSON` (`TEXT` and `CLASSIFICATION` operators
  are rejected).

Requests that reference an ineligible operator are rejected with `400`.

| Field | Type | Required | Description |
|---|---|---|---|
| `operatorId` | string | yes | The ID of the Conversational Intelligence operator whose output supplies this field's value. Must match `^intelligence_operator_[0-7][0-9a-z]{25}$`. Cannot be changed after registration. |
| `operatorName` | string |  | Optional, display-only name of the operator. Stored as supplied and not validated against the operator. |
| `field` | string | yes | Path to the property in the operator's output schema that supplies this field's value. Rules: - one or two segments separated by `.` — a top-level property (`leadScore`) or one level of nesting (`scores.leadScore`); - each segment contains only letters, digits and `_`; array indexing (such as `items[0]`) is not supported; - the path must exist in the output schema of the operator's latest active version and resolve to a property of type `number` or `integer`. |

## IntelligenceOperatorSourceUpdate

Updatable fields of a custom field mapping sourced from a Conversational
Intelligence operator. At least one field must be present. Currently
only `field` can be modified; `operatorId` and `operatorName` cannot be
updated.

| Field | Type | Required | Description |
|---|---|---|---|
| `field` | string |  | New path to the property in the operator's output schema. Follows the same rules as `field` at registration: one or two `.`-separated segments of letters, digits and `_`, resolving to a `number` or `integer` property on the operator's latest active version. |

## LongRunningOperationStatus

The valid status values for long-running operations.

Type: string enum: PENDING, RUNNING, CANCELLED, COMPLETED, FAILED

## MappingCategory

The category of the custom field. Supported values:
- `MEASURE`: a numeric value that can be aggregated and queried as a
  measure in Conversations Insights.

Type: string enum: MEASURE

## OperationError

The error details for a failed operation, embedded inside a 200 OK operation envelope.

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) | yes | Twilio-specific error code |
| `message` | string | yes | A human readable error message |
| `httpStatusCode` | integer (int32) | yes | HTTP status code that would have been returned for a synchronous failure |
| `detail` | string |  | Additional context about the failure |

## PaginationMeta

The pagination metadata containing navigation tokens and result information.
By convention, this schema should be added to the response payload's
'meta' attribute.

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer | yes | The actual number of items returned in this response. May be less than the requested pageSize for the last page. |
| `previousToken` | string |  | Token to fetch the previous page of results. Only included if there is a previous page, otherwise omitted. |
| `nextToken` | string |  | Token to fetch the next page of results. Only included if there is a next page, otherwise omitted. |

## QueryDefinition

Structured query definition that specifies what data to retrieve and how to filter, group, and order it

| Field | Type | Required | Description |
|---|---|---|---|
| `measures` | array of string |  | Array of measures to retrieve, representing quantitative values or metrics to be calculated |
| `dimensions` | array of string |  | Array of dimensions to retrieve, representing categorical attributes for grouping and organizing data |
| `filters` | array of object |  | Nested filter conditions. Always use `op` and `expressions`. |
| `orderBy` | array of object |  | Specifications for sorting the query results by specific fields in ascending or descending order |

## QueryJobListResponse

A paginated list of async query operations for the account.

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `QueryJobStatusResponse` | yes |  |
| `meta` | `PaginationMeta` | yes |  |

## QueryJobStatusResponse

The status response for an async query operation.
Conforms to LongRunningOperationStatusResponse from Twilio API Standards.

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string (Proc_JobTtid) | yes | The unique identifier for the asynchronous query operation, in TTID format. |
| `status` | `LongRunningOperationStatus` | yes |  |
| `statusUrl` | string (uri) |  |  |
| `createdAt` | string (date-time) | yes |  |
| `completedAt` | string (date-time) |  | The time when the operation reached a terminal state (CANCELLED, COMPLETED, or FAILED), in RFC 3339 UTC format. Null while the operation is still PENDING or RUNNING. |
| `error` | allOf(`OperationError`) |  | The error details, present only when status is FAILED. |
| `resultUrl` | string (uri) |  | The URL to retrieve query results, present only when status is COMPLETED. Supports pagination via the pageSize and pageToken query parameters. |
| `resultId` | string |  | The identifier of the results resource, present only when status is COMPLETED. Equal to operationId, since results are keyed by the operation ID. |
| `resultRetentionPeriod` | string (duration) |  | The duration for how long results are retained, in ISO 8601 format. |

## QueryJobSubmitResponse

The initial 202 response for an async query submission.
Conforms to LongRunningOperation202Response from Twilio API Standards.

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string (Proc_JobTtid) | yes | The unique identifier for the asynchronous query operation, in TTID format. |
| `status` | `LongRunningOperationStatus` | yes |  |
| `statusUrl` | string (uri) | yes | The URI to poll for operation status. |
| `createdAt` | string (date-time) | yes | The time when the operation was accepted, in RFC 3339 UTC format. |

## SourceType

The kind of entity that supplies the custom field's value. Each value has
a matching property on `entityMetadata` that carries that source's
details. Supported values:
- `INTELLIGENCE_OPERATOR`: the value is read from the output of a
  Conversational Intelligence operator. Details go in
  `entityMetadata.intelligenceOperator`.

Type: string enum: INTELLIGENCE_OPERATOR

