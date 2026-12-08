# Conversation Orchestrator 2.0.0 — ConversationsV2Configuration

## GET /v2/ControlPlane/Configurations

operationId: `ListConfiguration`

List Configurations

Retrieve a list of Configurations.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Maximum number of items to return in a single response |
| `pageToken` | query | string |  | A URL-safe, base64-encoded token representing the page of results to return |
| `memoryStoreId` | query | string |  | Filter configurations by Memory Store ID |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## POST /v2/ControlPlane/Configurations

operationId: `CreateConfiguration`

Create a Configuration

Create a new Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string | yes | A human-readable name for the configuration. Limited to 32 characters. |
| `description` | string | yes | Human-readable description for the configuration. |
| `conversationGroupingType` | string enum: GROUP_BY_PROFILE, GROUP_BY_PARTICIPANT_ADDRESSES, GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE | yes | Type of Conversation grouping strategy: - `GROUP_BY_PROFILE`: Groups Communications by resolved Profile from the Memory Store. A Profile is looked up or created for `CUSTOMER` Participant types. All Communications from the same Profile are in the same Conversation, regardless of address or channel. - `GROUP_BY_PARTICIPANT_ADDRESSES`: Groups Communications by Participant addresses across all channels. A customer using +18005550100 will be in the same Conversation whether they contact by SMS, WhatsApp, or RCS. - `GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE`: Groups Communications by both Participant addresses AND channel. A customer using +18005550100 by SMS will be in a different Conversation than the same customer by Voice. |
| `memoryStoreId` | string | yes | The memory store ID that Conversation Orchestrator uses for profile resolution. |
| `channelSettings` | object |  |  |
| `statusCallbacks` | array of object |  | A list of webhook configurations. |
| `intelligenceConfigurationIds` | array of string |  | A list of Conversational Intelligence configuration IDs. |
| `memoryExtractionEnabled` | boolean |  | Whether memory extraction is enabled for conversations under this configuration. Defaults to false. |
| `conversationsV1Bridge` | object |  | Configuration for Conversations V1 bridge. When set, messaging channels route through Conversations V1. Use this to integrate with existing Conversations V1 applications. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted - Operation created for asynchronous processing | object |
| 400 | Bad Request (`BadRequest`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## GET /v2/ControlPlane/Configurations/{id}

operationId: `FetchConfiguration`

Fetch Configuration

Retrieve a Configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
| 404 | Not Found (`NotFound`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## PUT /v2/ControlPlane/Configurations/{id}

operationId: `UpdateConfiguration`

Update Configuration

Update an existing Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string |  | A human-readable name for the configuration. Limited to 32 characters. |
| `description` | string | yes | Human-readable description for the configuration. |
| `conversationGroupingType` | string enum: GROUP_BY_PROFILE, GROUP_BY_PARTICIPANT_ADDRESSES, GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE | yes | Type of Conversation grouping strategy: - `GROUP_BY_PROFILE`: Groups Communications by resolved Profile from the Memory Store. A Profile is looked up or created for `CUSTOMER` Participant types. All Communications from the same Profile are in the same Conversation, regardless of address or channel. - `GROUP_BY_PARTICIPANT_ADDRESSES`: Groups Communications by Participant addresses across all channels. A customer using +18005550100 will be in the same Conversation whether they contact by SMS, WhatsApp, or RCS. - `GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE`: Groups Communications by both Participant addresses AND channel. A customer using +18005550100 by SMS will be in a different Conversation than the same customer by Voice. |
| `memoryStoreId` | string | yes | The Memory Store ID for profile resolution. |
| `channelSettings` | object | yes |  |
| `statusCallbacks` | array of object |  |  |
| `intelligenceConfigurationIds` | array of string |  | A list of Conversational Intelligence configuration IDs. |
| `memoryExtractionEnabled` | boolean |  | Whether memory extraction is enabled for conversations under this configuration. Defaults to false. |
| `conversationsV1Bridge` | object |  | Configuration for Conversations V1 bridge. When set, messaging channels route through Conversations V1. Use this to integrate with existing Conversations V1 applications. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted - Operation created for asynchronous processing | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## PATCH /v2/ControlPlane/Configurations/{id}

operationId: `PatchConfiguration`

Patch Configuration

Partially update a Configuration. Only fields present in the request body are changed; omitted fields are left untouched. For `channelSettings`, an omitted channel key is preserved, a channel key mapped to a value replaces that channel's settings, and a channel key explicitly mapped to `null` removes it.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string |  | A human-readable name for the configuration. Limited to 32 characters. |
| `description` | string |  | Human-readable description for the configuration. |
| `conversationGroupingType` | string enum: GROUP_BY_PROFILE, GROUP_BY_PARTICIPANT_ADDRESSES, GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE |  | Type of Conversation grouping strategy: - `GROUP_BY_PROFILE`: Groups Communications by resolved Profile from the Memory Store. A Profile is looked up or created for `CUSTOMER` Participant types. All Communications from the same Profile are in the same Conversation, regardless of address or channel. - `GROUP_BY_PARTICIPANT_ADDRESSES`: Groups Communications by Participant addresses across all channels. A customer using +18005550100 will be in the same Conversation whether they contact by SMS, WhatsApp, or RCS. - `GROUP_BY_PARTICIPANT_ADDRESSES_AND_CHANNEL_TYPE`: Groups Communications by both Participant addresses AND channel. A customer using +18005550100 by SMS will be in a different Conversation than the same customer by Voice. |
| `memoryStoreId` | string |  | The Memory Store ID for profile resolution. |
| `channelSettings` | object |  | Channel-specific settings to merge onto the existing channelSettings map. A channel key mapped to a value replaces that channel's settings; a channel key explicitly mapped to null removes it; an omitted channel key is left untouched. |
| `statusCallbacks` | array of object |  |  |
| `intelligenceConfigurationIds` | array of string |  | A list of Conversational Intelligence configuration IDs. |
| `memoryExtractionEnabled` | boolean |  | Whether memory extraction is enabled for conversations under this configuration. |
| `conversationsV1Bridge` | object |  | Configuration for Conversations V1 bridge. When set, messaging channels route through Conversations V1. Use this to integrate with existing Conversations V1 applications. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted - Operation created for asynchronous processing | object |
| 400 | Bad Request (`BadRequest`) | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |

## DELETE /v2/ControlPlane/Configurations/{id}

operationId: `DeleteConfiguration`

Delete Configuration

Delete a Configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes |  |
| `Idempotency-Key` | header | string |  | Client-generated UUID key to ensure idempotent behavior. Submitting the same key returns the original response without creating a duplicate operation. Keys are scoped to account + region with a 24-hour TTL. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted - Operation created for asynchronous processing | object |
| 404 | Not Found (`NotFound`) | object |
| 409 | Conflict (`Conflict`) | object |
| 429 | Too Many Requests (`TooManyRequests`) | object |
| 500 | Internal Server Error (`InternalServerError`) | object |
| 503 | Service Unavailable (`ServiceUnavailable`) | object |
