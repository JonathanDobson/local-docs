# Twilio Memory API 1.0 — schemas

## AcceptedResponse

Generic acceptance response for asynchronous operations.

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Confirmation message for the operation. |

## ArrayValidationRule

Validation for array dataType.

| Field | Type | Required | Description |
|---|---|---|---|
| `minItems` | integer |  | Minimum number of items |
| `maxItems` | integer |  | Maximum number of items |
| `ruleType` | string enum: ARRAY | yes | Discriminator field indicating this is an array validation rule. |

## BaseOperationPayload

Payload for operations with no fields beyond the standard ones, such as bulk trait updates and CSV imports.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: BASE | yes |  |
| `totalCount` | integer (int64) |  | Total number of items to be processed. |
| `succeededCount` | integer (int64) |  | Number of items successfully processed. |
| `failedCount` | integer (int64) |  | Number of items that failed processing. |
| `failedEventOrdinals` | array of string |  | List of ordinal identifiers (row indices or event coordinates) that failed processing. Provided for diagnostic purposes. May be truncated for large failure sets. |

## BooleanValidationRule

Validation for boolean dataType (no extra properties)

| Field | Type | Required | Description |
|---|---|---|---|
| `ruleType` | string enum: BOOLEAN | yes | Discriminator field indicating this is a boolean validation rule. |

## BulkOperationCreatedResponse

Response for bulk profile operations.

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Confirmation message for the operation. |
| `operationId` | allOf(`ProfileOperationID`) |  |  |
| `createdAt` | string (date-time) |  | ISO 8601 timestamp when the operation was created. |
| `statusUrl` | string |  | URL to query the operation status. |

## ColumnMappingItem

Mapping of a CSV header column to the trait fields

| Field | Type | Required | Description |
|---|---|---|---|
| `columnName` | string | yes | The name of the column in the CSV header |
| `traitGroup` | string | yes | The trait group to which this trait belongs |
| `traitName` | string | yes | The name of the trait in the trait group |

## Communication

A single communication within a conversation across channels including SMS, Voice, Email, etc. Contains fields that are relevant to an agent to maintain session memory.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique communication identifier. |
| `channelId` | string |  | Channel-specific ID (optional). |
| `content` | `CommunicationContent` | yes |  |
| `createdAt` | string (date-time) |  | When communication was created. |
| `updatedAt` | string (date-time) |  | When communication was last updated. |
| `author` | `Participant` | yes |  |
| `recipients` | array of object | yes | Communication recipients |

## CommunicationContent

Content of a communication.

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string |  | Primary text content (optional). |

## ConversationID

A unique identifier for the conversation using Twilio Type ID (TTID) format.

Type: string

## CreateDataMappingInput

A data mapping connects external data sources to a Memory Store, enabling automatic
ingestion and mapping of data to profile traits.

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | `DataMappingName` | yes |  |
| `description` | string |  | A human readable description of this resource, up to 512 characters. |
| `isEnabled` | boolean |  | Flag indicating whether the data mapping is active. When true, data will be ingested and mapped according to the configuration. When false, the data mapping will be inactive and no data will be ingested into the Memory Store. |
| `mappingTo` | `DataMappingToTypes` | yes |  |
| `mappingFrom` | `DataMappingFromTypes` | yes |  |

## CreateDataMappingSuggestionInput

Request to generate suggested mappings from a set of source fields to the requested
destination type.

| Field | Type | Required | Description |
|---|---|---|---|
| `mappingFrom` | `DataMappingFromTypes` | yes |  |
| `mappingTo` | `DataMappingSuggestionToTypes` | yes |  |

## CreateEntitiesInput

Request body for writing entities.

| Field | Type | Required | Description |
|---|---|---|---|
| `entities` | array of `EntityInput` | yes | The entities to write. Each one names its own type and is validated against it. If any fails validation, none are written. |

## CreateObservationExtractionStrategyInput

Payload for creating an Observation Extraction Strategy. `displayName` must be unique within the
account for this resource type and cannot be changed afterwards. At least one of
`allowedCategories` or `prohibitedCategories` must be provided with a non-empty list.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `allowedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy extracts. Replaces the existing list on update. |
| `prohibitedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy must never extract. Replaces the existing list on update. |
| `displayName` | `ObservationExtractionStrategyName` | yes |  |

## CreateObservationsRequest

Request payload for creating one or more observations. Supports creation of up to 10 observations.

| Field | Type | Required | Description |
|---|---|---|---|
| `observations` | array of `ObservationCreateRequest` | yes | Array of observations to create in a single batch operation. |

## CreateSummariesRequest

Request payload for creating one or more conversation summaries. Supports creation of up to 10 summaries.

| Field | Type | Required | Description |
|---|---|---|---|
| `summaries` | array of `SummaryCore` | yes | Array of summaries to create in a single batch operation. |

## CreateTraitExtractionStrategyInput

Payload for creating a Trait Extraction Strategy. `displayName` must be unique within the account
for this resource type and cannot be changed afterwards.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `definitions` | array of `TraitExtractionDefinition` |  | The traits this strategy infers. Replaces the existing list on update. |
| `displayName` | `TraitExtractionStrategyName` | yes |  |
| `storeId` | string | yes | The Memory Store whose Trait Registry every definition in this strategy resolves against. The store is a property of the strategy, not of an individual definition, and is immutable after creation. |

## DataMapping

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | `DataMappingName` | yes |  |
| `description` | string |  | A human readable description of this resource, up to 512 characters. |
| `isEnabled` | boolean |  | Flag indicating whether the data mapping is active. When true, data will be ingested and mapped according to the configuration. When false, the data mapping will be inactive and no data will be ingested into the Memory Store. |
| `mappingTo` | `DataMappingToTypes` | yes |  |
| `mappingFrom` | `DataMappingFromTypes` | yes |  |
| `id` | string | yes | The unique identifier for the data mapping. |
| `createdAt` | string (date-time) | yes | The ISO 8601 timestamp when the data mapping was created. |
| `updatedAt` | string (date-time) | yes | The ISO 8601 timestamp when the data mapping was last updated. |
| `version` | integer | yes | The current version number of the DataMapping. Incremented on each successful update. |

## DataMappingCore

Writable fields of a data mapping. Every field is optional here; the PATCH request body
wraps this schema and requires at least one. Composed into CreateDataMappingInput via allOf.

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | `DataMappingName` |  |  |
| `description` | string |  | A human readable description of this resource, up to 512 characters. |
| `isEnabled` | boolean |  | Flag indicating whether the data mapping is active. When true, data will be ingested and mapped according to the configuration. When false, the data mapping will be inactive and no data will be ingested into the Memory Store. |
| `mappingTo` | `DataMappingToTypes` |  |  |

## DataMappingFromCloudAppDataSet

Configuration for mapping from a TDI dataset backed by a cloud app (CRM) source.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: DATASET_CLOUDAPP | yes | The source data type, which determines the source of the data and the required configuration parameters. |
| `datasetId` | string | yes | The unique identifier of the TDI dataset to connect. |

## DataMappingFromIngress

Configuration for mapping from ingress column names provided directly in the request.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: INGRESS | yes | The source data type, which determines the source of the data and the required configuration parameters. |
| `columns` | array of string | yes | The list of ingress column names that serve as the source fields. |

## DataMappingFromTypes

Details of where to map data items from. Each data mapping from type has its own set of configuration
parameters and source specific properties.

Type: oneOf(`DataMappingFromIngress`, `DataMappingFromCloudAppDataSet`, `DataMappingFromWarehouseDataSet`)

## DataMappingFromWarehouseDataSet

Configuration for mapping from a TDI dataset backed by a warehouse source.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: DATASET_WAREHOUSE | yes | The source data type, which determines the source of the data and the required configuration parameters. |
| `datasetId` | string | yes | The unique identifier of the TDI dataset to connect. |

## DataMappingList

| Field | Type | Required | Description |
|---|---|---|---|
| `dataMappings` | array of `DataMapping` |  | List of DataMappings associated with the Memory Store. |
| `meta` | `Meta` |  |  |

## DataMappingName

Name of the data mapping.

Type: string

## DataMappingSuggestion

A suggested mapping of source fields to the requested destination type.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The unique identifier for this suggestion. |
| `mappingFrom` | `DataMappingFromTypes` | yes |  |
| `mappingTo` | `DataMappingSuggestionResultTypes` | yes |  |
| `createdAt` | string (date-time) | yes | The ISO 8601 timestamp when the suggestion was created. |
| `expiresAt` | string (date-time) | yes | The ISO 8601 timestamp when the suggestion expires and is no longer retrievable. |

## DataMappingSuggestionList

| Field | Type | Required | Description |
|---|---|---|---|
| `dataMappingSuggestions` | array of `DataMappingSuggestion` |  | List of suggested mappings generated for the Memory Store. |
| `meta` | `Meta` |  |  |

## DataMappingSuggestionResultTypes

Details of the generated suggestions. Each destination type has its own set of
configuration parameters and destination specific properties.

Type: oneOf(`DataMappingSuggestionToTraitsResult`)

## DataMappingSuggestionToTraits

Configuration for generating suggestions that map to traits in a Memory Store.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: TRAITS | yes | The destination type. |

## DataMappingSuggestionToTraitsResult

AI-generated suggestions that map source fields to traits in a Memory Store.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: TRAITS | yes | The destination type. |
| `mappings` | array of `DataMappingSuggestionTraitItem` | yes | The list of AI-generated mapping suggestions with confidence scores. |

## DataMappingSuggestionToTypes

Destination configuration for a suggested mapping request.

Type: oneOf(`DataMappingSuggestionToTraits`)

## DataMappingSuggestionTraitItem

A suggested field-to-trait mapping with its confidence score and rationale.

| Field | Type | Required | Description |
|---|---|---|---|
| `mapping` | `MappingTraitItem` | yes |  |
| `confidence` | number (double) | yes | Confidence score for this suggestion. Higher values indicate a stronger match. |
| `rationale` | string | yes | A concise explanation of why the source field was matched to this trait. |

## DataMappingToTraits

Configuration for mapping data to traits in a Memory Store.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: TRAITS | yes | The destination data type, which determines where to write the data and the required configuration parameters. |
| `mappings` | array of `MappingTraitItem` | yes | The list of field to trait mappings. |

## DataMappingToTypes

Details of where to map data items to. Each data mapping to type has its own set of configuration
parameters and destination specific properties.

Type: oneOf(`DataMappingToTraits`)

## DataMappingType

The type of data mapping defining how data flows into the Memory Store.

Type: string enum: INGRESS, DATASET_CLOUDAPP, DATASET_WAREHOUSE

## EntitiesAccepted

Confirmation that a request was accepted, with the operation that tracks it.

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string |  |  |
| `operationId` | string | yes | Identifies the operation that tracks the request until it is applied. |
| `entityIds` | array of string |  | The identifier of each entity, in the order they were sent. An entity that names its own `id`, or whose type declares no keys, has its identifier here. An entity whose type declares keys and that names no `id` is `null`: if its keys already identify an entity, the write keeps that entity's identifier, so read it by its keys instead. |

## EntitiesMeta

Pagination cursors for a page of entities.

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property that contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  | The number of entities returned in this page of results. |
| `nextToken` | string |  | The token for the next page of results, absent on the last page. |
| `previousToken` | string |  | The token for the previous page of results, absent on the first page. |

## Entity

A structured item held by a store, whose keys and properties are declared by its Entity
Type.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The unique identifier for this entity, which does not change when its values do. |
| `entityType` | `EntityTypeName` | yes |  |
| `subject` | allOf(`EntityReferenceId`) | yes | The profile or other entity this entity is held under. |
| `source` | `EntitySource` | yes |  |
| `createdAt` | string (date-time) | yes | When this entity was first stored. |
| `updatedAt` | string (date-time) | yes | When this entity's present values were observed: the `occurredAt` of the write that set them, or the time it was processed if it gave none. |
| `deletedAt` | string (date-time) |  | When this entity was deleted. Absent unless it has been. A deleted entity keeps its identifier, and stops appearing in lists and queries. |
| `keys` | allOf(`EntityKeys`) |  | The values that identify this entity. Absent for a type that declares no keys. |
| `properties` | allOf(`EntityProperties`) | yes | The entity's values. |

## EntityInput

One entity to write.

| Field | Type | Required | Description |
|---|---|---|---|
| `entityType` | `EntityTypeName` | yes |  |
| `subject` | allOf(`EntityReferenceId`) | yes | The profile or other entity this entity is held under, which has to be one of the entity type's subject types. It decides where the entity is stored and cannot be changed once written. |
| `source` | `EntitySource` | yes |  |
| `occurredAt` | string (date-time) |  | When this entity's values were observed or produced, as distinct from when the write was received. It becomes the entity's `updatedAt`, and defaults to the time the request is processed. A write replaces the stored values only when this is later than their `updatedAt`. Required for `twilio-consent`. |
| `id` | string |  | An optional caller-supplied identifier, so that an entity later in the same request can reference this one. It is kept for the entity's lifetime. For a keyed type, the first write of a key fixes the entity's identifier, later writes of that key keep it, and a write naming a different one is rejected. Omit it to have one assigned. |
| `properties` | allOf(`EntityProperties`) | yes | The entity's values, validated against its type. |
| `keys` | allOf(`EntityKeys`) |  | The values that identify this entity, validated against the keys its type declares. The first key is required; a later one may be left out. Omit this for a type that declares no keys. |

## EntityKeys

Key values, as a map of key name to value. On an entity these are the values that
identify it; in a query they narrow the results, and any key you leave out is
unconstrained. Entity types that declare no keys have none. A reference key carries the
referenced identifier, or the resolved reference when the read set `expand`.

Type: object

## EntityList

A page of entities.

| Field | Type | Required | Description |
|---|---|---|---|
| `entities` | array of `Entity` |  | The page of entities. |
| `meta` | `EntitiesMeta` |  |  |

## EntityPatch

The changes to merge over an entity's present values.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | `EntitySource` | yes |  |
| `occurredAt` | string (date-time) |  | When this change was observed or produced, as distinct from when the request was received. It becomes the entity's `updatedAt`, and defaults to the time the request is processed. The change applies only when this is later than the entity's present `updatedAt`. Required for `twilio-consent`. |
| `properties` | allOf(`EntityProperties`) | yes | The properties to change, merged over the entity's present values. A property set to `null` is removed. The merged result is validated against the entity type. |

## EntityProperties

An entity's values, as a map of property name to value. Every property is declared by the
entity's type.

Type: object

## EntityPropertyName

The name of a key or property declared by an Entity Type.

Type: string

## EntityQuery

The subject, keys, and time range to narrow a read of one entity type by.

| Field | Type | Required | Description |
|---|---|---|---|
| `entityType` | `EntityTypeName` | yes |  |
| `subject` | allOf(`EntityReferenceId`) | yes | The identifier of the subject to read under, such as the profile a consent is held for. |
| `keys` | `EntityKeys` |  |  |
| `occurredAfter` | string (date-time) |  | Only return entities whose `updatedAt` is at or after this time. |
| `occurredBefore` | string (date-time) |  | Only return entities whose `updatedAt` is before this time. |
| `pageSize` | integer |  | The maximum number of entities to return per page. |
| `pageToken` | string |  | The token for the page of results to retrieve. |
| `orderBy` | string enum: ASC, DESC |  | The order of results by `updatedAt`. Defaults to newest first. |

## EntityReferenceId

The identifier of a referenced entity, profile, or conversation. It is the value a
reference property carries, and the form an entity's subject takes. The identifier states which kind of thing it names, so the
type is not repeated alongside it. A reference to a built-in type that names something
the platform already holds, such as a profile or a conversation, carries that
resource's own identifier.

Type: string

## EntitySource

Where this entity came from, as `{company}/{product}/{version}`, optionally followed by
further path segments. The `twilio` company namespace is reserved for entities written by
Twilio itself.

Type: string

## EntityTypeName

The name of an Entity Type registered for the store. Names beginning `twilio-` are
built-in types.

Type: string

## FullTrait

Full metadata about a trait, beyond the name value pair.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The name of the trait. |
| `value` | `TraitValue` |  |  |
| `traitGroup` | string | yes | The trait group name to which this trait belongs. |
| `timestamp` | string (date-time) |  | The time the trait was created or last updated. |
| `source` | string |  | Caller-set, descriptive, untrusted provenance metadata. Must follow the {company}/{product}/{version}/* convention. "twilio" is a reserved company name, only usable by authenticated internal callers. |

## Identifier

Represents a single identifier value paired with its `idType`. Write operations obey limits, uniqueness, and normalization rules configured via identifier settings.

| Field | Type | Required | Description |
|---|---|---|---|
| `idType` | string | yes | Identifier type as configured in the service's Identity Resolution Settings. |
| `value` | string | yes | Raw value captured for the identifier. The service may normalize this value according to the `normalization` rule defined in the identifier settings before storage or matching (for example E.164 formatting for phone numbers). |

## IdentifierConfig

| Field | Type | Required | Description |
|---|---|---|---|
| `idType` | string | yes | Name of the identifier type. Usual values are email, phone, external_id etc. |
| `matchingAlgo` | string enum: exact, fuzzy |  | The algorithm to use for matching identifier values. - `exact`, exact string match. - `fuzzy`, low precision match allowing for some variations. |
| `matchingThreshold` | integer |  | The `fuzzy` matching threshold percentage. |
| `limit` | integer |  | Maximum number of historical values to retain. |
| `limitPolicy` | string enum: fifo, lifo |  | Removal policy to apply when the number of values exceeds the limit and is based on the timestamp of the request when the identifier was added. - `fifo`: First In First Out, removes the oldest values first. - `lifo`: Last In First Out, removes the most recent values first. |
| `enforceUnique` | boolean |  | When enabled, more than one profile may not share the same identifier value. Adding a shared identifier to a second profile may trigger a merge. Disabling creates a compound identifier where merges are only triggered if two or more identifiers satisfy a matching rule. |
| `normalization` | string enum: phone, email, trim, none |  | Normalization to apply to the identifier value before storing and matching. - `phone`: Normalize phone numbers to E.164 format. - `email`: Normalize email addresses by coverting to lowercase and removing spaces. - `trim`: Removes spaces from both ends of the string. - `none`: No normalization. **Important Note for Phone Number Normalization:** When using the `phone` normalization option, please adhere to the following guidelines to ensure proper formatting: - All US numbers must be at least valid 10 digit phone numbers with area code. They may also include or omit the "+1" prefix. - Non-US numbers must include a 1-3 digit country code (a "+" prefix is optional). Non-US national formats are not supported and will be interpreted as US numbers. |

## IdentifierSet

All the known values for a specific identifier type. These are normalized according to the corresponding identifier settings and ordered chronologically. It includes any promoted values from traits and explicitly set values from API calls, both historical and current.

| Field | Type | Required | Description |
|---|---|---|---|
| `idType` | string | yes | Identifier type defined in Identity Resolution Settings. |
| `values` | array of string | yes | Server managed collection of stored values for the identifier type. Identifier values are normalized according to the corresponding identifier settings and ordered chronologically. |

## IdentifierUpdate

| Field | Type | Required | Description |
|---|---|---|---|
| `idType` | string | yes | The identifier type to update (e.g., email, phone). |
| `oldValue` | string | yes | Existing stored value to replace. |
| `newValue` | string | yes | New value to store for the identifier. Normalization rules from the corresponding identifier settings apply. |

## IdentityProfileID

The canonical profile ID.

Type: string

## IdentityProfilesMeta

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  |  |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## IdentityResolutionSettings

| Field | Type | Required | Description |
|---|---|---|---|
| `identifierConfigs` | array of `IdentifierConfig` | yes | List of identifier types and their resolution settings. |
| `matchingRules` | array of string | yes | Priority list of identifiers to locate profiles to apply new data to, or for determining if two existing profiles should merge. Individual rules are evaluated with `OR` logic between them, meaning that satisfying any single rule will trigger a match. Each rule is a single identifier type; compound rules are not supported. Rules are evaluated in order. - If no rule matches against existing profiles, a new profile will be created. - If a rule matches to a single existing profile, the profile will be updated. - If a rule matches to multiple existing profiles, those existing profiles will be merged. |
| `version` | integer | yes | The current version number of the Identity Resolution Settings. Incremented on each successful update. |

## IdentityResolutionSettingsCore

Identity Resolution settings help determine if a new profile should be created,
or if the incoming conversation should be added to an existing profile. These
settings resolve how profiles are looked up and which profiles should merge together.

| Field | Type | Required | Description |
|---|---|---|---|
| `identifierConfigs` | array of `IdentifierConfig` | yes | List of identifier types and their resolution settings. |
| `matchingRules` | array of string | yes | Priority list of identifiers to locate profiles to apply new data to, or for determining if two existing profiles should merge. Individual rules are evaluated with `OR` logic between them, meaning that satisfying any single rule will trigger a match. Each rule is a single identifier type; compound rules are not supported. Rules are evaluated in order. - If no rule matches against existing profiles, a new profile will be created. - If a rule matches to a single existing profile, the profile will be updated. - If a rule matches to multiple existing profiles, those existing profiles will be merged. |

## ImportID

The import operation ID.

Type: string

## MappingTraitItem

Maps a field from a source to a Trait in the Memory Store.

| Field | Type | Required | Description |
|---|---|---|---|
| `expression` | string | yes | The expression identifying the field/column in the source. |
| `traitGroup` | string | yes | The name of the Trait Group to map to. |
| `traitName` | string | yes | The name of the trait within the Trait Group to map to. |

## MemoryRetrievalRequest

Request payload for retrieving profile memories with advanced filtering and semantic search.

| Field | Type | Required | Description |
|---|---|---|---|
| `conversationId` | `ConversationID` |  | Required for session memory and query expansion. |
| `query` | string |  | Hybrid search query for finding relevant memories. Omit to use query expansion to generate query from previous 10 communications in conversation. |
| `beginDate` | string (date-time) |  | Start date for filtering memories (inclusive). |
| `endDate` | string (date-time) |  | End date for filtering memories (exclusive). |
| `communicationsLimit` | integer |  | Maximum number of conversational session memories to return. If omitted or set to 0, no session memories will be fetched. |
| `observationsLimit` | integer |  | Maximum number of observation memories to return. If omitted, defaults to 20. If set to 0, no observation memories will be fetched. |
| `summariesLimit` | integer |  | Maximum number of summary memories to return. If omitted, defaults to 5. If set to 0, no summary memories will be fetched. |
| `relevanceThreshold` | number (double) |  | Minimum relevance score threshold for observations and summaries to be returned. Only memories with a relevance score greater than or equal to this threshold will be included in the response. This threshold only applies when results are ranked by relevance. When results are returned in most-recent order, this field has no effect. |

## MemoryRetrievalResponse

Response containing retrieved profile memories organized by type.

| Field | Type | Required | Description |
|---|---|---|---|
| `observations` | array of `RecallObservationInfo` | yes | Array of observation memories. |
| `summaries` | array of `RecallSummaryInfo` | yes | Array of summary memories derived from observations at the end of conversations. |
| `communications` | array of `Communication` | yes | Array of recent communication context. |
| `meta` | object | yes | Metadata about the retrieval operation. |

## Meta

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  | The number of items returned in this page of results. |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## NumberValidationRule

Validation for number dataType.

| Field | Type | Required | Description |
|---|---|---|---|
| `min` | number |  | Minimum value |
| `max` | number |  | Maximum value |
| `ruleType` | string enum: NUMBER | yes | Discriminator field indicating this is a number validation rule. |

## ObservationBase

Core mutable properties for creating observation objects.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string |  | The main content of the observation. |
| `occurredAt` | string (date-time) |  | The timestamp when the observation originally occurred. |
| `source` | string |  | The source system that generated this observation. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `conversationIds` | array of `ConversationID` |  | Array of conversation IDs associated with this observation. |

## ObservationCategory

A single suggested observation category. Shares the shape of an extraction strategy's
allowed/prohibited categories, so an edited suggestion can be saved onto a strategy verbatim.

| Field | Type | Required | Description |
|---|---|---|---|
| `headline` | string | yes | Short human-readable name for the category. |
| `description` | string | yes | One sentence stating what the category captures (or, for a prohibited category, excludes). |
| `examples` | array of string | yes | Short example observations that would fall under this category. |

## ObservationCore

Core mutable properties for creating observation objects.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string | yes | The main content of the observation. |
| `occurredAt` | string (date-time) | yes | The timestamp when the observation originally occurred. |
| `source` | string | yes | The source system that generated this observation. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `conversationIds` | array of `ConversationID` |  | Array of conversation IDs associated with this observation. |

## ObservationCreateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string | yes | The main content of the observation. |
| `occurredAt` | string (date-time) | yes | The timestamp when the observation originally occurred. |
| `source` | string | yes | The source system that generated this observation. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `conversationIds` | array of `ConversationID` |  | Array of conversation IDs associated with this observation. |

## ObservationCreatedResponse

Response for batch observation creation.

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Confirmation message for the operation. |

## ObservationExtractionStrategy

An Observation Extraction Strategy customizes which categories of observation are extracted from
a conversation. It is account scoped and store agnostic.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `allowedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy extracts. Replaces the existing list on update. |
| `prohibitedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy must never extract. Replaces the existing list on update. |
| `displayName` | `ObservationExtractionStrategyName` | yes |  |
| `id` | string | yes | The unique identifier for the Observation Extraction Strategy. |
| `createdAt` | string (date-time) | yes | The ISO 8601 timestamp when the strategy was created. |
| `updatedAt` | string (date-time) | yes | The ISO 8601 timestamp when the strategy was last updated. |
| `version` | integer | yes | The current version number of the strategy. Incremented on each successful update. |

## ObservationExtractionStrategyCore

Mutable fields of an Observation Extraction Strategy. Used directly as the PATCH request body
(all fields optional). Composed into CreateObservationExtractionStrategyInput via allOf.
`displayName` is deliberately absent because it is immutable after creation.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `allowedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy extracts. Replaces the existing list on update. |
| `prohibitedCategories` | array of `ObservationCategory` |  | Categories of observation this strategy must never extract. Replaces the existing list on update. |

## ObservationExtractionStrategyList

A page of Observation Extraction Strategies belonging to the Twilio account.

| Field | Type | Required | Description |
|---|---|---|---|
| `observationExtractionStrategies` | array of `ObservationExtractionStrategy` |  | List of Observation Extraction Strategies associated with the Twilio account. |
| `meta` | `Meta` |  |  |

## ObservationExtractionStrategyName

Unique, immutable name identifying an Observation Extraction Strategy within the account.

Type: string

## ObservationID

A unique identifier for the observation using Twilio Type ID (TTID) format.

Type: string

## ObservationInfo

A transient and mutable observation memory associated with a profile.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string |  | The main content of the observation. |
| `occurredAt` | string (date-time) |  | The timestamp when the observation originally occurred. |
| `source` | string |  | The source system that generated this observation. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `conversationIds` | array of `ConversationID` |  | Array of conversation IDs associated with this observation. |
| `id` | `ObservationID` | yes |  |
| `createdAt` | string (date-time) | yes | The timestamp when the observation was created. |
| `updatedAt` | string (date-time) | yes | The timestamp when the observation was last updated. |

## ObservationsMeta

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  |  |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## OperationPayload

Operation-specific progress and status details. The `type` field identifies which shape applies.

Type: oneOf(`BaseOperationPayload`)

## OperationPayloadBase

Fields shared by every operation type, regardless of shape.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes | Identifies which fields, if any, are present beyond the standard ones. `BASE` means only the standard fields are present. |
| `totalCount` | integer (int64) |  | Total number of items to be processed. |
| `succeededCount` | integer (int64) |  | Number of items successfully processed. |
| `failedCount` | integer (int64) |  | Number of items that failed processing. |
| `failedEventOrdinals` | array of string |  | List of ordinal identifiers (row indices or event coordinates) that failed processing. Provided for diagnostic purposes. May be truncated for large failure sets. |

## OperationResult

Operation-specific output. Present when status is COMPLETED.

Type: oneOf(`OperationResultResourceId`)

## OperationResultResourceId

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: RESOURCE_ID | yes |  |
| `id` | string | yes | The identifier of the created or affected resource. |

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

## Participant

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Participant identifier. |
| `name` | string | yes | Participant display name |
| `type` | `ParticipantType` |  | Type of Participant in the Conversation |
| `profileId` | string |  | The canonical profile ID. |
| `address` | string | yes | Address of the Participant (e.g., phone number, email address) |
| `channel` | string enum: VOICE, SMS, RCS, EMAIL, WHATSAPP, CHAT, API, SYSTEM | yes | The channel on which the message originated |

## ParticipantType

Type of Participant in the Conversation

Type: string enum: HUMAN_AGENT, CUSTOMER, AI_AGENT, AGENT, UNKNOWN

## PatchProfileTraitsRequest

A batch of trait writes.

| Field | Type | Required | Description |
|---|---|---|---|
| `traits` | array of `TraitPatch` | yes |  |

## Profile

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `ProfileID` |  |  |
| `createdAt` | string (date-time) |  | The time the profile was created. |
| `traits` | `TraitGroups` |  |  |

## ProfileData

Data for creating or updating a profile, including traits.

| Field | Type | Required | Description |
|---|---|---|---|
| `traits` | `TraitGroups` |  |  |

## ProfileID

The canonical profile ID.

Type: string

## ProfileImportCreatedResponse

Response for a successfully created profile import task.

| Field | Type | Required | Description |
|---|---|---|---|
| `importId` | string | yes | ID of the import task. |
| `url` | string | yes | Pre-signed URL to upload the CSV via a single PUT request. |
| `operationId` | allOf(`ProfileOperationID`) |  |  |
| `createdAt` | string (date-time) |  | ISO 8601 timestamp when the operation was created. |
| `statusUrl` | string |  | URL to query the operation status. |

## ProfileOperationID

The ID of an asynchronous profile domain operation.

Type: string

## ProfileOperationStatusResponse

Status and progress information for an asynchronous profile domain operation.

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | `ProfileOperationID` | yes |  |
| `status` | string enum: PENDING, RUNNING, CANCELLED, COMPLETED, FAILED | yes | Current operation status: - PENDING: Operation accepted but not yet started - RUNNING: Operation is actively processing - CANCELLED: Operation was cancelled by user - COMPLETED: Operation finished successfully - FAILED: Operation failed and cannot complete |
| `createdAt` | string (date-time) | yes | ISO 8601 timestamp when the operation was created. |
| `completedAt` | string (date-time) |  | ISO 8601 timestamp when the operation reached a terminal state. Null if still active. |
| `error` | object |  | Error details when status is FAILED. Similar to RFC 9457 (Problem Details for HTTP APIs). Null for non-failed operations. |
| `payload` | `OperationPayload` |  |  |

## ProfilePatch

| Field | Type | Required | Description |
|---|---|---|---|
| `traits` | `TraitGroups` |  |  |

## ProfilesMeta

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string |  | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer |  |  |
| `nextToken` | string |  |  |
| `previousToken` | string |  |  |

## RecallObservationInfo

A transient and mutable observation memory associated with a profile.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string | yes | The main content of the observation. |
| `occurredAt` | string (date-time) | yes | The timestamp when the observation originally occurred. |
| `source` | string | yes | The source system that generated this observation. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `conversationIds` | array of `ConversationID` |  | Array of conversation IDs associated with this observation. |
| `id` | `ObservationID` | yes |  |
| `createdAt` | string (date-time) | yes | The timestamp when the observation was created. |
| `updatedAt` | string (date-time) | yes | The timestamp when the observation was last updated. |
| `score` | number (double) |  | The relevance score of the observation in relation to the query. Higher values indicate greater relevance. This field is omitted when results are returned in most-recent order. This may occur when no query is provided and one cannot be inferred from the conversation context, or when the system defaults to chronological retrieval to ensure high availability. |

## RecallSummaryInfo

A summary memory derived from conversations.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string |  | The source system that generated the summary. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `content` | string | yes | The main content of the summary. |
| `occurredAt` | string (date-time) | yes | The timestamp when the summary was originally created. |
| `conversationId` | `ConversationID` | yes |  |
| `id` | `SummaryID` | yes |  |
| `createdAt` | string (date-time) | yes | The timestamp when the summary was created. |
| `updatedAt` | string (date-time) | yes | The timestamp when the summary was last updated. |
| `score` | number (double) |  | The relevance score of the summary in relation to the query. Higher values indicate greater relevance. This field is omitted when results are returned in most-recent order. This may occur when no query is provided and one cannot be inferred from the conversation context, or when the system defaults to chronological retrieval to ensure high availability. |

## ServiceList

| Field | Type | Required | Description |
|---|---|---|---|
| `stores` | array of string |  | List of Memory Store IDs associated with the Twilio account. |
| `meta` | `Meta` |  |  |

## ServiceRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Store. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |

## Store

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Store. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |
| `id` | string | yes | The unique identifier for the Memory Store |
| `status` | string enum: QUEUED, PROVISIONING, ACTIVE, FAILED | yes | The current status of the Memory Store. A store begins in the QUEUED state as it is scheduled for processing. It then moves to PROVISIONING at the beginning of processing. It transitions to ACTIVE once all dependent resources are provisioned, including Conversational Intelligence capabilities. If there is an issue provisioning resources, the store will move to the FAILED state. |
| `intelligenceServiceId` | string | yes | The ID of the associated intelligence service that was provisioned for memory extraction. |
| `version` | integer | yes | The current version number of the Memory Store. Incremented on each successful update. |
| `dataAsOf` | string (date-time) |  | The time up to which data sent to this Memory Store has been processed by downstream systems. Equals the time the Memory Store was created when no data has been processed yet. Omitted when no value is available. Represents a high water mark for ingested data. |

## StoreBase

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Store. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |

## StringValidationRule

Validation for string dataType.

| Field | Type | Required | Description |
|---|---|---|---|
| `pattern` | string |  | Regex pattern (max 1000 chars) |
| `minLength` | integer |  | Minimum string length |
| `maxLength` | integer |  | Maximum string length |
| `ruleType` | string enum: STRING | yes | Discriminator field indicating this is a string validation rule. |

## SummariesCreatedResponse

Response for batch summary creation.

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string | yes | Confirmation message for the operation. |

## SummaryCore

Core mutable properties for creating summary objects.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string |  | The source system that generated the summary. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `content` | string | yes | The main content of the summary. |
| `occurredAt` | string (date-time) | yes | The timestamp when the summary was originally created. |
| `conversationId` | `ConversationID` | yes |  |

## SummaryCorePatch

Core mutable properties for updating summary objects. All fields are optional for PATCH operations.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string |  | The source system that generated the summary. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `content` | string |  | The main content of the summary. |
| `occurredAt` | string (date-time) |  | The timestamp when the summary was originally created. If not provided, defaults to the time the summary was received. |
| `conversationId` | `ConversationID` |  |  |

## SummaryID

A unique identifier for the summary using Twilio Type ID (TTID) format.

Type: string

## SummaryInfo

A summary memory derived from conversations.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string |  | The source system that generated the summary. Allows letters, numbers, spaces, periods, underscores, hyphens, and forward slashes. |
| `content` | string | yes | The main content of the summary. |
| `occurredAt` | string (date-time) | yes | The timestamp when the summary was originally created. |
| `conversationId` | `ConversationID` | yes |  |
| `id` | `SummaryID` | yes |  |
| `createdAt` | string (date-time) | yes | The timestamp when the summary was created. |
| `updatedAt` | string (date-time) | yes | The timestamp when the summary was last updated. |

## TraitDefinition

A Trait is a single attribute or characteristic of a profile, such as age, location, or preferences.

| Field | Type | Required | Description |
|---|---|---|---|
| `dataType` | string enum: STRING, NUMBER, BOOLEAN, ARRAY, | yes | Data type of the Trait, such as STRING, NUMBER, BOOLEAN, ARRAY. For DELETE operations in PATCH requests, set this to an empty string ("") to mark the trait for deletion. |
| `description` | string |  | Description of the Trait, providing additional context or information. |
| `validationRule` | `ValidationRule` |  |  |
| `idTypePromotion` | string |  | The name of the identifier type to promote the trait value to, such as ''email'', ''phone'', ''user_id'', etc. This allows the trait to be mapped to an identifier in Identity Resolution. The identifier type should be configured in the Identity Resolution Settings. |

## TraitExtractionDefinition

One trait to infer, and how. Trait keys are unique within a strategy, so two strategies may both
cover the same trait with different instructions.

| Field | Type | Required | Description |
|---|---|---|---|
| `traitGroup` | string | yes | The name of the Trait Group containing the trait to infer. |
| `traitName` | string | yes | The name of the trait within the Trait Group to infer. Must be 1-128 characters, camelCase (start with a lowercase letter, followed by letters and numbers only). |
| `instructions` | string |  | Free-text guidance telling the extractor how to infer this trait. |

## TraitExtractionStrategy

A Trait Extraction Strategy lists the traits to infer from a conversation and how to infer them.
It is account scoped and names the Memory Store its definitions resolve against.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `definitions` | array of `TraitExtractionDefinition` |  | The traits this strategy infers. Replaces the existing list on update. |
| `displayName` | `TraitExtractionStrategyName` | yes |  |
| `storeId` | string | yes | The Memory Store whose Trait Registry every definition in this strategy resolves against. The store is a property of the strategy, not of an individual definition, and is immutable after creation. |
| `id` | string | yes | The unique identifier for the Trait Extraction Strategy. |
| `createdAt` | string (date-time) | yes | The ISO 8601 timestamp when the strategy was created. |
| `updatedAt` | string (date-time) | yes | The ISO 8601 timestamp when the strategy was last updated. |
| `version` | integer | yes | The current version number of the strategy. Incremented on each successful update. |

## TraitExtractionStrategyCore

Mutable fields of a Trait Extraction Strategy. Every field is optional here; the PATCH request
body wraps this schema and requires at least one. Composed into CreateTraitExtractionStrategyInput via allOf.
`displayName` and `storeId` are deliberately absent because they are immutable after creation:
re-pointing a strategy at a different Memory Store would orphan every definition it holds.

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | A human readable description of this strategy. May be empty. |
| `isEnabled` | boolean |  | Flag indicating whether the strategy is active. When false, conversation configurations that reference it fall back to the default extraction behaviour. |
| `definitions` | array of `TraitExtractionDefinition` |  | The traits this strategy infers. Replaces the existing list on update. |

## TraitExtractionStrategyList

A page of Trait Extraction Strategies belonging to the Twilio account.

| Field | Type | Required | Description |
|---|---|---|---|
| `traitExtractionStrategies` | array of `TraitExtractionStrategy` |  | List of Trait Extraction Strategies associated with the Twilio account. |
| `meta` | `Meta` |  |  |

## TraitExtractionStrategyName

Unique, immutable name identifying a Trait Extraction Strategy within the account.

Type: string

## TraitGroup

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Trait Group |
| `description` | string |  | description of the Trait Group |
| `traits` | object |  | Map of traits that are part of this Trait Group, where the key is the trait name and the value is the trait's definition. |
| `version` | integer | yes | The current version number of the Trait Group. Incremented on each successful update. |

## TraitGroupCore

A Trait Group is a collection of related traits. 
Traits are lasting facts about a customer such as their name, location, or preferences.

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Provides a unique and addressable name to be assigned to this Trait Group |
| `description` | string |  | description of the Trait Group |
| `traits` | object |  | Map of traits that are part of this Trait Group, where the key is the trait name and the value is the trait's definition. |

## TraitGroupRequest

Payload schema for creating Trait Groups.

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | Unique name of the Trait Group |
| `description` | string |  | description of the Trait Group |
| `traits` | object |  | Map of traits belonging to this Trait Group, keyed by trait name. |

## TraitGroups

Multiple trait groups.

Type: object

## TraitPatch

A single trait write, with optional source and occurredAt metadata. Set the value to null to remove the trait.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The name of the trait. |
| `traitGroup` | string | yes | The trait group name to which this trait belongs. |
| `value` | `TraitValue` |  |  |
| `source` | string |  | Caller-set, descriptive, untrusted provenance metadata. Must follow the {company}/{product}/{version}/* convention. "twilio" is a reserved company name, only usable by authenticated internal callers. |
| `occurredAt` | string (date-time) |  | When the value was actually observed or produced, as distinct from when the write was received. Optional; defaults to write time if omitted. |

## TraitValue

The value of a trait. Can be a string, integer, boolean, or an array of these types (arrays cannot contain nested arrays).

Type: object

## TwilioError

A generic error object communicating client and server side API errors.

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  | The Twilio error code. |
| `message` | string |  | A human readable message describing the error. |
| `more_info` | string |  | A URL to a [Twilio error directory](https://www.twilio.com/docs/api/errors) page with more information about the error code. |
| `status` | integer (int32) |  | The HTTP status code for the error. |

## TwilioServiceErrorResponse

An error, in the Problem Details format of [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), with the Twilio error code added.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string (uri-reference) | yes | A URL to the [Twilio error directory](https://www.twilio.com/docs/api/errors) page for the error code. |
| `title` | string | yes | A short summary of the kind of error, the same for every occurrence of it. |
| `status` | integer | yes | The HTTP status code of the response. |
| `detail` | string |  | An explanation of this occurrence of the error. |
| `instance` | string (uri-reference) |  | The path of the request that failed. |
| `code` | integer | yes | The Twilio error code. |

## ValidationRule

Type: oneOf(`StringValidationRule`, `NumberValidationRule`, `BooleanValidationRule`, `ArrayValidationRule`)

