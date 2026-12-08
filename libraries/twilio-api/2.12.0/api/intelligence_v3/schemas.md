# Twilio Conversational Intelligence API v3 — schemas

## Action

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: WEBHOOK | yes | The type of Action to be performed after the Rule is triggered. Supported Actions are: - `WEBHOOK`: A webhook Action sends an HTTP request to a specified URL with Rule execution results. |
| `method` | string enum: POST | yes | The HTTP method to be used when performing the Action. Must be set to `POST`. |
| `url` | string (uri) | yes | The URL endpoint where the Action will send the HTTP request containing the Rule execution results. |

## Channel

Communication channel type.

Type: string enum: VOICE, SMS, RCS, EMAIL, WHATSAPP, CHAT, API, SYSTEM

## ClassificationResult

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` | yes |  |
| `id` | string | yes | A unique identifier for the Operator Result. Assigned by Twilio (TTID). |
| `accountId` | string | yes | The ID of the Account that created the Language Operator. |
| `intelligenceConfiguration` | `IntelligenceConfigurationReference` | yes |  |
| `conversationId` | string | yes | The `id` of the Conversation attached to the Operator Result. |
| `operator` | `OperatorReference` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp for when the Operator Result was created. |
| `referenceIds` | array of string | yes | The `id`s of objects related to this Operator Result. |
| `executionDetails` | `ExecutionDetails` | yes |  |
| `metadata` | object | yes |  |
| `result` | object | yes | The actual result from executing the Language Operator with `CLASSIFICATION` output format. |

## Communication

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `CommunicationTtid` | yes |  |
| `participantId` | `ParticipantTtid` | yes |  |
| `content` | `Content` | yes |  |
| `createdAt` | string (date-time) | yes | The timestamp for when the Communication was created. |

## CommunicationTtid

Communication `id` from the attached Conversation.

Type: string

## ConfigurationTtid

The `id` of the Configuration for a Conversation.

Type: string

## Content

The content of the communication.

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string |  | The transcript of the communication. |

## Context

Controls what additional customer and enterprise context is made available to Language Operators when this Rule executes.

| Field | Type | Required | Description |
|---|---|---|---|
| `memory` | object |  | Configuration for passing Memory as context to Operators in this Rule (available only for Memory–enabled accounts). |
| `knowledge` | object |  | Configuration for passing Enterprise Knowledge as context to Operators in this Rule (available only for Enterprise Knowledge–enabled accounts). |

## Conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `ConversationTtid` | yes |  |
| `accountId` | string | yes | The ID of the account that owns the Conversation. |
| `name` | string | yes | Display name of the Conversation. |
| `status` | `ConversationStatus` | yes |  |
| `createdAt` | string (date-time) | yes | Timestamp for when the Conversation was created. |
| `updatedAt` | string (date-time) | yes | Timestamp for when the Conversation was last updated. |
| `intelligenceConfigurationIds` | array of `IntelligenceConfigurationTtid` | yes | The Intelligence Configuration(s) associated with the Conversation. |
| `conversationConfigurationId` | `ConfigurationTtid` | yes |  |
| `channels` | array of `Channel` | yes | The communication channel(s) included in the Conversation. |
| `channelIds` | array of string | yes | The underlying channel resource `id`s associated with this Conversation, such as a Call ID or Message ID. |
| `participants` | array of `Participant` | yes | Metadata for Participants of the Conversation. |
| `communications` | array of `Communication` | yes | Metadata for the Communications that make up the Conversation. |
| `operatorResultIds` | array of string | yes | List of Operator Result IDs generated from this Conversation. |

## ConversationListItem

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `ConversationTtid` | yes |  |
| `accountId` | string | yes | The ID of the account that owns the Conversation. |
| `name` | string | yes | Display name of the Conversation. |
| `status` | `ConversationStatus` | yes |  |
| `createdAt` | string (date-time) | yes | Timestamp for when the Conversation was created. |
| `updatedAt` | string (date-time) | yes | Timestamp for when the Conversation was last updated. |
| `intelligenceConfigurationIds` | array of `IntelligenceConfigurationTtid` | yes | The Intelligence Configuration(s) associated with the Conversation. |
| `conversationConfigurationId` | `ConfigurationTtid` | yes |  |
| `channels` | array of `Channel` | yes | The communication channel(s) included in the Conversation. |
| `channelIds` | array of string | yes | The underlying channel resource `id`s associated with this Conversation, such as a Call ID or Message ID. |
| `participants` | array of `Participant` | yes | Metadata for Participants of the Conversation. |
| `operatorResultIds` | array of string | yes | List of Operator Result IDs generated from this Conversation. |

## ConversationStatus

The status of the Conversation.

Type: string enum: ACTIVE, INACTIVE, CLOSED

## ConversationTtid

The `id` of the Conversation attached to the Operator Result.

Type: string

## CreateConfigurationRequest

Request body for creating a new Intelligence Configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | The display name of the Intelligence Configuration describing its purpose. |
| `description` | string |  | The description of the Intelligence Configuration further explaining its purpose. |
| `rules` | array of `RuleCreationRequestPayload` | yes | List of Intelligence Configuration Rules that govern when and how Language Operators run. Each Rule represents a bundle of Operators, Triggers, Context, and Actions to be executed by the Intelligence Configuration on a Conversation. A maximum of five (5) Rules are allowed per Intelligence Configuration. To create an Intelligence Configuration without any Rules configured yet, pass an empty array (`"rules": []`). The Configuration will not execute any Language Operators until at least one Rule has been added. |

## CreateOrUpdateOperatorRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `OperatorTtid` |  |  |
| `displayName` | string | yes | Display name of the Language Operator describing its purpose. |
| `description` | string |  | Description of the Language Operator further explaining its purpose. |
| `version` | integer |  | Numeric Operator version. Automatically incremented with each update on the resource, used to ensure integrity when updating the Operator. |
| `author` | `OperatorAuthorEnum` |  |  |
| `prompt` | string | yes | The natural language instructions used by the operator to analyze the conversation. Within the prompt, users can reference parameters using the `{{parameters.[param_name]}}` syntax. Parameter values are provided to the Operator by the Intelligence Configuration Rule at runtime. **Note**: Prompts will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their prompts omitted from the API. |
| `outputFormat` | `OperatorOutputFormat` | yes |  |
| `outputSchema` | `OperatorOutputSchema` |  |  |
| `trainingExamples` | array of `OperatorTrainingExample` |  | An array of example input/output pairs used to illustrate the intended behavior of the Language Operator. These examples help guide the model's understanding of expected input–output relationships and improve consistency during evaluation and testing. **Note**: Training examples will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their training examples omitted from the API. |
| `context` | `OperatorContext` |  |  |
| `parameters` | `OperatorParameters` |  |  |

## CreateRuleExecutionRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `intelligenceConfigurationId` | allOf(`IntelligenceConfigurationTtid`) | yes | The Intelligence Configuration identifier to execute the Rule within. |
| `ruleId` | allOf(`IntelligenceConfigurationRuleTtid`) | yes | The rule identifier to execute within the selected Intelligence Configuration. |
| `conversationId` | allOf(`ConversationTtid`) | yes | The Conversation identifier to execute the Rule against. |
| `rule` | `RuleOverride` |  |  |

## CustomerMemoryContext

Customer Memory applied to this Operator execution.

| Field | Type | Required | Description |
|---|---|---|---|
| `profileId` | string | yes | The customer profile `id` made available to the Language Operator for use during execution. |
| `memoryStoreId` | string | yes | The memory store `id` associated with the customer profile resolved. |

## ExecutionDetails

Details about the conditions under which the Operator executed.

| Field | Type | Required | Description |
|---|---|---|---|
| `trigger` | object | yes | Metadata for the trigger that generated this Operator Result. |
| `communications` | object | yes | Range of first and last communications in the Conversation that were processed during this Operator execution. |
| `channels` | array of string | yes | Communication channels included in the Conversation when this Operator was executed. |
| `participants` | array of object | yes | Metadata for the participants included in the Conversation when this Operator executed. |
| `resolvedContext` | `ResolvedContext` |  |  |

## ExtractionResult

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` | yes |  |
| `id` | string | yes | A unique identifier for the Operator Result. Assigned by Twilio (TTID). |
| `accountId` | string | yes | The ID of the Account that created the Language Operator. |
| `intelligenceConfiguration` | `IntelligenceConfigurationReference` | yes |  |
| `conversationId` | string | yes | The `id` of the Conversation attached to the Operator Result. |
| `operator` | `OperatorReference` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp for when the Operator Result was created. |
| `referenceIds` | array of string | yes | The `id`s of objects related to this Operator Result. |
| `executionDetails` | `ExecutionDetails` | yes |  |
| `metadata` | object | yes |  |
| `result` | object | yes | The actual result from executing the Language Operator with `EXTRACTION` output format. |

## IntelligenceConfiguration

An Intelligence Configuration defines how and when Language Operators execute for a given conversation.

To activate an Intelligence Configuration and trigger Operator execution, two conditions must be met:
1. The Intelligence Configuration must include at least one Rule.
2. The Intelligence Configuration must be attached to a Conversations Configuration via the Conversations API.
   Conversation traffic received by that Conversations Configuration determines when Rules are evaluated
   and executed.

An Intelligence Configuration that has no Rules or is not attached to a Conversations Configuration will not execute.

| Field | Type | Required | Description |
|---|---|---|---|
| `accountId` | string | yes | The ID of the Account that created the Intelligence Configuration. |
| `id` | string | yes | The unique identifier for the Intelligence Configuration. Assigned by Twilio (TTID). |
| `displayName` | string | yes | The display name of the Intelligence Configuration describing its purpose. |
| `description` | string |  | The description of the Intelligence Configuration further explaining its purpose. |
| `version` | integer | yes | The numeric version of the Intelligence Configuration. Automatically incremented with each update on the resource, used to ensure integrity when updating the Configuration. |
| `rules` | array of `Rule` | yes | List of Intelligence Configuration Rules that govern when and how Language Operators run. Each Rule represents a bundle of Operators, Triggers, Context, and Actions to be executed by the Intelligence Configuration on a Conversation. A maximum of five (5) Rules are allowed per Intelligence Configuration. |
| `dateCreated` | string (date-time) | yes | Timestamp of when the Intelligence Configuration was created. |
| `dateUpdated` | string (date-time) | yes | Timestamp of when the Intelligence Configuration was last updated. |

## IntelligenceConfigurationReference

Reference to the Intelligence Configuration that generated the Operator Result.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique identifier for a Intelligence Configuration that generated the Operator Result. Assigned by Twilio (TTID). |
| `ruleId` | string | yes | Unique identifier of the rule of the Intelligence Configuration that triggered the result. Assigned by Twilio (TTID). |
| `version` | integer | yes | Version of the Intelligence Configuration used to generate the Operator Result. |

## IntelligenceConfigurationRuleTtid

Unique identifier of the rule of the Intelligence Configuration that triggered the result. Assigned by Twilio (TTID).

Type: string

## IntelligenceConfigurationTtid

Unique identifier for a Intelligence Configuration that generated the Operator Result. Assigned by Twilio (TTID).

Type: string

## JSONResult

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` | yes |  |
| `id` | string | yes | A unique identifier for the Operator Result. Assigned by Twilio (TTID). |
| `accountId` | string | yes | The ID of the Account that created the Language Operator. |
| `intelligenceConfiguration` | `IntelligenceConfigurationReference` | yes |  |
| `conversationId` | string | yes | The `id` of the Conversation attached to the Operator Result. |
| `operator` | `OperatorReference` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp for when the Operator Result was created. |
| `referenceIds` | array of string | yes | The `id`s of objects related to this Operator Result. |
| `executionDetails` | `ExecutionDetails` | yes |  |
| `metadata` | object | yes |  |
| `result` | object | yes | The actual result from executing the Language Operator with `JSON` output format. Its structure depends on the `outputSchema` defined on the Operator. |

## KnowledgeBaseTtid

Knowledge base identifier

Type: string

## KnowledgeContext

Knowledge applied to this Operator execution.

| Field | Type | Required | Description |
|---|---|---|---|
| `bases` | array of string | yes | The `id`s of the Knowledge Base(s) made available to the Language Operator for use during execution. |

## KnowledgeSourceTtid

Knowledge source identifier

Type: string

## LanguageOperator

A Language Operator resource.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `OperatorTtid` |  |  |
| `displayName` | string |  | Display name of the Language Operator describing its purpose. |
| `description` | string |  | Description of the Language Operator further explaining its purpose. |
| `version` | integer |  | Numeric Operator version. Automatically incremented with each update on the resource, used to ensure integrity when updating the Operator. |
| `author` | `OperatorAuthorEnum` |  |  |
| `prompt` | string |  | The natural language instructions used by the operator to analyze the conversation. Within the prompt, users can reference parameters using the `{{parameters.[param_name]}}` syntax. Parameter values are provided to the Operator by the Intelligence Configuration Rule at runtime. **Note**: Prompts will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their prompts omitted from the API. |
| `outputFormat` | `OperatorOutputFormat` |  |  |
| `outputSchema` | `OperatorOutputSchema` |  |  |
| `trainingExamples` | array of `OperatorTrainingExample` |  | An array of example input/output pairs used to illustrate the intended behavior of the Language Operator. These examples help guide the model's understanding of expected input–output relationships and improve consistency during evaluation and testing. **Note**: Training examples will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their training examples omitted from the API. |
| `context` | `OperatorContext` |  |  |
| `parameters` | `OperatorParameters` |  |  |

## LanguageOperatorVersion

Full detail of a specific Language Operator version.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `OperatorTtid` |  |  |
| `displayName` | string |  | Display name of the Language Operator describing its purpose. |
| `description` | string |  | Description of the Language Operator further explaining its purpose. |
| `version` | integer |  | Numeric Operator version. Automatically incremented with each update on the resource, used to ensure integrity when updating the Operator. |
| `author` | `OperatorAuthorEnum` |  |  |
| `prompt` | string |  | The natural language instructions used by the operator to analyze the conversation. Within the prompt, users can reference parameters using the `{{parameters.[param_name]}}` syntax. Parameter values are provided to the Operator by the Intelligence Configuration Rule at runtime. **Note**: Prompts will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their prompts omitted from the API. |
| `outputFormat` | `OperatorOutputFormat` |  |  |
| `outputSchema` | `OperatorOutputSchema` |  |  |
| `trainingExamples` | array of `OperatorTrainingExample` |  | An array of example input/output pairs used to illustrate the intended behavior of the Language Operator. These examples help guide the model's understanding of expected input–output relationships and improve consistency during evaluation and testing. **Note**: Training examples will only be exposed for Custom Operators (`author` = `SELF`). Twilio-authored Operators (`author` = `TWILIO`) will have their training examples omitted from the API. |
| `context` | `OperatorContext` |  |  |
| `parameters` | `OperatorParameters` |  |  |
| `status` | `OperatorVersionStatus` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp of when this version was created. |

## ListConversationsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `ConversationListItem` | yes | List of conversations. |
| `meta` | object | yes |  |

## ListOperatorVersionsResponse

Paginated list of Operator versions.

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of object | yes | List of Operator versions. |
| `meta` | object | yes |  |

## ListOperatorsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `LanguageOperator` | yes | List of available Language Operators |
| `meta` | object | yes |  |

## MemoryProfileTtid

Customer Memory Profile identifier

Type: string

## MemoryStoreTtid

Customer Memory store identifier

Type: string

## Operator

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The unique identifier for the Language Operator to be executed by the Rule. Assigned by Twilio (TTID). |
| `version` | integer |  | The specific version of the Language Operator to execute. When provided, the Rule will use this exact version of the Operator. When omitted, the latest active version of the Operator is used at execution time. |
| `parameters` | object |  | Key-value mapping for parameters defined as part of the Operator schema. The key and value passed by the Rule must match the name and data type of the parameter defined in the Operator, respectively. These parameters will customize the behavior of the Operator when executed by the Rule via runtime substitution into the prompt. Note: For parameters of type `knowledge_base_and_source_ids`, the value must be passed in the following format: `knowledge_base_id:knowledge_source_id`. |

## OperatorAuthorEnum

The creator and maintainer of the Language Operator. 

Available values:
- `SELF` - Created and maintained by the customer (Custom Operator)
- `TWILIO` - Created and maintained by Twilio (Twilio-Authored Operator)

Type: string enum: SELF, TWILIO

## OperatorContext

Optionally specifies which contextual data sources (Memory, Knowledge) the operator can access during execution. Context objects will be passed in by the Intelligence Configuration Rule at runtime.

**Note**: this simply gives the LLM access to these context objects – ultimately the LLM will determine whether to actually call for context at runtime.

| Field | Type | Required | Description |
|---|---|---|---|
| `memory` | object |  | Defines whether the Operator has access to Memory (past conversational memories and profile traits). |
| `knowledge` | object |  | Defines whether the Operator has access to organizational Knowledge Sources (e.g., policies, FAQs, scripts) at runtime. |

## OperatorOutputFormat

The structure of the result returned by the Language Operator (specific to what the LLM returns, not the entirety of the Operator Result resource).

Available values:
- `TEXT`:  The Operator will return plaintext from the LLM.
- `JSON`: the Operator will return a structured object with schema defined in `output_schema`
- `CLASSIFICATION`: The Operator will return the determined classifier string.

Type: string enum: TEXT, JSON, CLASSIFICATION

## OperatorOutputSchema

Required for `JSON` output only. this will be set to a JSON Schema object describing the properties & data types of the response. Please see https://platform.openai.com/docs/guides/structured-outputs#supported-schemas 

Will include the following keywords:
- `type` : Must be set to `object`
- `properties`:  An object containing the property names and their data types you would like the LLM to return

Additional details on JSON output formatting:
- The root level `type` of a JSON schema must be set to `object`
- The following property data types are supported : `string`, `number`, `boolean`, `integer`, `object`, `array`, `anyOf`
- Definitions with `$defs` / `$ref` are supported
- Max 100 object properties and 10 levels of nesting are supported
- Max 1000 enum values across all enum properties are supported
- Notable JSON Schema keywords not supported include:
  - For `strings`: `minLength`, `maxLength`
  - For `objects`: `patternProperties`, `unevaluatedProperties`, `propertyNames`, `minProperties`, `maxProperties`
  - For `arrays`: `unevaluatedItems`, `contains`, `minContains`, `maxContains`, `uniqueItems`
- Structured Operator Results will be returned in the same order as the ordering of keys in the schema
- In the event an Operator execution request is refused for safety reasons the Operator Result API response will include a new field called `refusal` to indicate that the LLM refused to fulfill the request
- Twilio will automatically set `additionalProperties` to false and specify all provided fields as required (constraints of Structured Outputs). You don't need to pass these fields as part of your JSON schema. Twilio will automatically overwrite any user-provided values for these fields.

Type: object

## OperatorOverride

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The operator id (as configured in the stored rule) to override. |
| `parameters` | object | yes | Parameter overrides merged into the stored operator's parameters. |

## OperatorParameter

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: STRING, INTEGER, NUMBER, BOOLEAN, KNOWLEDGE_BASE_AND_SOURCE_IDS | yes | The data type of the parameter (e.g., STRING, INTEGER). Available values: STRING, INTEGER, NUMBER, BOOLEAN, KNOWLEDGE_BASE_AND_SOURCE_IDS KNOWLEDGE_BASE_AND_SOURCE_IDS is a special type of parameter that refers to a Memora Knowledge Source, prefixed with its Knowledge Base container. Support for KB type = plaintext only. During Intelligence Configuration creation, this parameter is linked to a specific Knowledge Source. The operator receives the resolved plaintext at runtime and injects it into the prompt. The value of this parameter is expected to be passed in the following format: knowledge_base_id:knowledge_source_id. |
| `default` | object |  | Default value to use in the prompt if no value is provided by the Intelligence Configuration. Note: knowledge_base_and_source_ids does not support the default attribute, but all other param types do allow for a default value. |
| `required` | boolean |  | Whether this parameter must be set at Operator execution time. Defaults to false if not provided. |
| `description` | string |  | A human-readable description of the parameter. |

## OperatorParameters

Defines the schema of the parameters that are provided when running the operator, including required and optional values that determine the operator's behavior.
The values of the parameters themselves are passed in by the attached Intelligence Configuration.

Type: object

## OperatorReference

Reference to the Language Operator that generated the Operator Result.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The `id` of the Language Operator. |
| `version` | integer | yes | Version of the Language Operator used to generate the Operator Result. |
| `parameters` | object | yes | Parameter values used for Operator execution, provided by the Rule at runtime. This object contains a dictionary of parameter keys and their corresponding values. |

## OperatorResultContext

Snapshot of the Operator's access to contextual data at runtime.
Includes whether Customer Memory and Knowledge Bases were made available to the Operator for use during execution.

| Field | Type | Required | Description |
|---|---|---|---|
| `customerMemory` | `CustomerMemoryContext` |  |  |
| `knowledge` | `KnowledgeContext` |  |  |

## OperatorResultTtid

A unique identifier for the Operator Result. Assigned by Twilio (TTID).

Type: string

## OperatorResultsResponseBase

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` | yes |  |
| `id` | string | yes | A unique identifier for the Operator Result. Assigned by Twilio (TTID). |
| `accountId` | string | yes | The ID of the Account that created the Language Operator. |
| `intelligenceConfiguration` | `IntelligenceConfigurationReference` | yes |  |
| `conversationId` | string | yes | The `id` of the Conversation attached to the Operator Result. |
| `operator` | `OperatorReference` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp for when the Operator Result was created. |
| `referenceIds` | array of string | yes | The `id`s of objects related to this Operator Result. |
| `executionDetails` | `ExecutionDetails` | yes |  |
| `metadata` | object | yes |  |

## OperatorResultsResponseV1

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` |  |  |

## OperatorTrainingExample

| Field | Type | Required | Description |
|---|---|---|---|
| `input` | string | yes | A sample input text that demonstrates the type of content the Operator processes. |
| `output` | string | yes | The expected output corresponding to the provided input example. This value must be consistent with the defined `output_format` and `output_schema` of the Operator. |

## OperatorTtid

The unique identifier for the Language Operator. Assigned by Twilio (TTID).

Type: string

## OperatorVersionStatus

The lifecycle status of an Operator version.

Available values:
- `PREVIEW`: Available but restricted to internal/testing visibility. Normal execution.
- `ACTIVE`: Available for normal use.
- `DEPRECATED`: Still executes normally, but a Warn event is emitted via the Watch product lifecycle system. Customers should migrate to a newer version.
- `RETIRED`: Hard failure on execution. An Error is logged in Watch. Customers must manually update their Intelligence Configuration to a valid version.

Type: string enum: PREVIEW, ACTIVE, DEPRECATED, RETIRED

## OutputFormat

The output format set on the Operator that generated this result. Determines the structure of the `result` object.

Type: string

## PaginatedConfigurationResponse

The response object returned when listing Intelligence Configurations.

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `IntelligenceConfiguration` | yes | The list of Intelligence Configurations owned by this account. |
| `meta` | object | yes | The metadata for Pagination |

## Participant

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `ParticipantTtid` | yes |  |
| `name` | string |  | Participant display name. |
| `type` | string |  | Type of participant in the conversation. Available types: - `CUSTOMER` - `HUMAN_AGENT` - `AI_AGENT` - `AGENT` - `UNKNOWN` |
| `addressValues` | array of string | yes | Participant address values (for example, a phone number or sender identifier). |

## ParticipantTtid

The `id` of the Participant in the Conversation.

Type: string

## ResolvedContext

The context that was actually used by the operator during execution

| Field | Type | Required | Description |
|---|---|---|---|
| `memory` | object |  | The customer profile that was accessed. null if no memory was accessed. Either observations and/or traits from the profile were used by the LLM to generate the result. |
| `knowledge` | object |  | Knowledge source IDs with their respective knowledge base ID that was accessed and used by the LLM to generate the result. null if no knowledge was accessed. |

## Rule

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | The unique identifier for the Rule. Assigned by Twilio (TTID). |
| `operators` | array of `Operator` | yes | List of Operators to be executed by the Rule. Maximum of five (5) Operators allowed per Rule. |
| `triggers` | array of `Trigger` | yes | List of Triggers that determine when to activate the Rule. Maximum of one (1) Trigger allowed per Rule. |
| `actions` | array of `Action` | yes | List of Actions to be performed after the Rule is triggered. Maximum of two (2) Actions allowed per Rule. |
| `context` | `Context` |  |  |

## RuleCreationRequestPayload

| Field | Type | Required | Description |
|---|---|---|---|
| `operators` | array of `Operator` | yes | List of Operators to be executed by the Rule. Minimum of one (1) and maximum of five (5) Operators allowed per Rule. |
| `triggers` | array of `Trigger` |  | List of Triggers that determine when to activate the Rule. Maximum of one (1) Trigger allowed per Rule. |
| `actions` | array of `Action` | yes | List of Actions to be performed after the Rule is triggered. Maximum of two (2) Actions allowed per Rule. |
| `context` | `Context` |  |  |

## RuleOverride

Optional per-execution overrides applied to the stored rule before execution. When omitted, the stored rule executes unchanged. Only operators[].parameters is overridable; any other field is not part of this schema and is ignored.

| Field | Type | Required | Description |
|---|---|---|---|
| `operators` | array of `OperatorOverride` | yes | Operator parameter overrides, merged key-by-key into the stored operator's parameters (override wins on matching keys; unspecified keys retain their stored values). Operators in the stored rule not referenced here execute with their stored parameters unchanged. |

## RuleUpdateRequestPayload

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Optional field used when updating an existing Rule within an Intelligence Configuration. When provided, the Rule with this `id` is updated; when omitted, a new Rule is created. |
| `operators` | array of `Operator` | yes | List of Operators to be executed by the Rule. Minimum of one (1) and maximum of five (5) Operators allowed per Rule. |
| `triggers` | array of `Trigger` |  | List of Triggers that determine when to activate the Rule. Maximum of one (1) Trigger allowed per Rule. |
| `actions` | array of `Action` | yes | List of Actions to be performed after the Rule is triggered. Maximum of two (2) Actions allowed per Rule. |
| `context` | `Context` |  |  |

## SystemMetaData

| Field | Type | Required | Description |
|---|---|---|---|
| `resolvedModel` | string |  | The underlying LLM model used for this execution. |
| `latencyMs` | integer | yes | Operator execution time in milliseconds. |
| `inputCharacters` | integer | yes | Number of characters in the input sent to the model. Aligns with the billing unit. |
| `outputCharacters` | integer | yes | Number of characters in the model's response. Aligns with the billing unit. |
| `inputTruncated` | boolean | yes | Whether the conversation input was truncated to fit the model's context window. |

## TextResult

| Field | Type | Required | Description |
|---|---|---|---|
| `outputFormat` | `OutputFormat` | yes |  |
| `id` | string | yes | A unique identifier for the Operator Result. Assigned by Twilio (TTID). |
| `accountId` | string | yes | The ID of the Account that created the Language Operator. |
| `intelligenceConfiguration` | `IntelligenceConfigurationReference` | yes |  |
| `conversationId` | string | yes | The `id` of the Conversation attached to the Operator Result. |
| `operator` | `OperatorReference` | yes |  |
| `dateCreated` | string (date-time) | yes | Timestamp for when the Operator Result was created. |
| `referenceIds` | array of string | yes | The `id`s of objects related to this Operator Result. |
| `executionDetails` | `ExecutionDetails` | yes |  |
| `metadata` | object | yes |  |
| `result` | object | yes | The actual result from executing the Language Operator with `TEXT` output format. |

## Trigger

| Field | Type | Required | Description |
|---|---|---|---|
| `on` | string enum: COMMUNICATION, CONVERSATION_END, CONVERSATION_INACTIVE | yes | The conversational lifecycle event that will activate execution of the Rule. Available values are: - `COMMUNICATION`: Trigger the Rule on each communication within the Conversation. - `CONVERSATION_END`: Trigger the Rule when the Conversation moves to the `closed` state - `CONVERSATION_INACTIVE`: Trigger the Rule when the Conversation moves to `inactive` state |
| `parameters` | object |  | Additional configuration to modify Trigger behavior. Only applies to certain Trigger types. |

## UpdateConfigurationRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | The display name of the Intelligence Configuration describing its purpose. |
| `description` | string |  | The description of the Intelligence Configuration further explaining its purpose. |
| `rules` | array of `RuleUpdateRequestPayload` | yes | List of Intelligence Configuration Rules that govern when and how Language Operators run. Each Rule represents a bundle of Operators, Triggers, Context, and Actions to be executed by the Intelligence Configuration on a Conversation. A maximum of five (5) Rules are allowed per Intelligence Configuration. |

