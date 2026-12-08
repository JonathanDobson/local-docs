# Twilio - Insights 1.1.0 — TwilioInsightsConfig

## GET /v3/ControlPlane/ConversationInsights/CustomFieldMappings

operationId: `ListCustomFieldMappings`

List custom measure field mappings for an account

Returns the custom field mappings registered for the account, one page at
a time. Use `pageSize` to limit the number of mappings returned, and pass
`meta.nextToken` from a response as `pageToken` to fetch the next page.
On the last page, `meta.nextToken` is `null`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | A page of custom field mappings registered for the account. | `CustomFieldMappingsList` |
| 400 | Bad request | object |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## POST /v3/ControlPlane/ConversationInsights/CustomFieldMappings

operationId: `CreateCustomFieldMapping`

Register a custom measure field mapping

Registers a custom field for the account. `entityMetadata.sourceType`
selects where the field's value comes from, and the matching property on
`entityMetadata` (`intelligenceOperator` for `INTELLIGENCE_OPERATOR`)
carries its details. Only the `MEASURE` category is supported for now.

The request is validated before the mapping is created:
- `name` contains only letters, digits and `_`, and is not already
  registered for the account (otherwise `409`);
- `description`, when present, is at most 150 characters;
- for `INTELLIGENCE_OPERATOR`, the operator has an active version with
  `outputFormat` `JSON`, and `entityMetadata.intelligenceOperator.field`
  is one or two `.`-separated segments that resolve to a `number` or
  `integer` property in that version's output schema (otherwise `400`);
- the account has a free slot in the category; by default an account can
  register up to 3 custom measures (otherwise `403`). Use
  `GET /v3/ControlPlane/ConversationInsights/CustomFieldMappingsCapacity`
  to check the remaining slots.

Create-only: if a mapping with the same `name` already exists for the
account, `409` is returned with the existing mapping's `id` and nothing
is changed. To modify an existing mapping, use
`PATCH /v3/ControlPlane/ConversationInsights/CustomFieldMappings/{mappingId}`.

Request body (application/json): `CustomFieldMappingRequest`

| Response | Description | Body |
|---|---|---|
| 201 | The custom field mapping was created. | `CustomFieldMappingResponse` |
| 400 | The request is invalid. One of: - a required property (`category`, `name`, `entityMetadata`, `entityMetadata.sourceType`, `operatorId`, `field`) is missing, or `category` / `sourceType` is not a supported value; - `name` is empty or contains characters other than letters, digits and `_`, or `description` is longer than 150 characters; - `entityMetadata` does not carry the property that matches its `sourceType`, or carries any other property; - `operatorId` is not a valid operator ID; - the operator has no active version or its `outputFormat` is not `JSON`; - `field` has more than two segments, contains unsupported characters, or does not resolve to a `number` or `integer` property in the operator's output schema. | object |
| 401 | Unauthorized request | object |
| 403 | The account has reached its limit of custom measures (default 3), or does not have access to custom field mappings. | object |
| 409 | A mapping with this `name` already exists for the account. Names are unique per account across every `sourceType`, so this applies regardless of which entity either mapping is sourced from or whether the payload matches. Nothing is changed. `params.id` carries the existing mapping's `id`; use `PATCH` on it to modify the mapping. | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
| 503 | The operator details needed to validate the registration could not be retrieved from Conversational Intelligence. No mapping was created; retry after the `Retry-After` interval. | object |

## GET /v3/ControlPlane/ConversationInsights/CustomFieldMappings/{mappingId}

operationId: `FetchCustomFieldMapping`

Fetch a custom field mapping

Returns a single custom field mapping by its `mappingId`. The `ETag`
response header identifies the mapping's current version; supply it as
`If-Match` on `PATCH` to guard against concurrent updates.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `mappingId` | path | string | yes | The unique identifier of the custom field mapping, as returned in `id` when the mapping was created. |

| Response | Description | Body |
|---|---|---|
| 200 | The custom field mapping. | `CustomFieldMappingResponse` |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## PATCH /v3/ControlPlane/ConversationInsights/CustomFieldMappings/{mappingId}

operationId: `PatchCustomFieldMapping`

Update a custom field mapping

Partially updates an existing custom field mapping. Only the properties
present in the body are changed. The updatable properties depend on the
mapping's `sourceType`; for `INTELLIGENCE_OPERATOR`, only
`entityMetadata.intelligenceOperator.field` can be updated today.

The new `field` is validated the same way as at registration: it must be
one or two `.`-separated segments of letters, digits and `_`, and resolve
to a `number` or `integer` property in the output schema of the
operator's latest active version.

The mapping's `id`, `name`, `category`, `createdAt` and owning entity
never change. Sending a `field` value equal to the current one is a no-op that
returns `200` without modifying the mapping, so the operation is
idempotent. Supply `If-Match` with the `ETag` returned by `GET`, `POST`
or a previous `PATCH` to guard against concurrent updates.

Values already ingested are not recomputed; results processed after the
update use the new `field`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `mappingId` | path | string | yes | The unique identifier of the custom field mapping, as returned in `id` when the mapping was created. |
| `If-Match` | header | string |  | ETag of the custom field mapping, as returned in the `ETag` response header. When supplied, the update is applied only if the mapping has not changed since that ETag was issued; otherwise `412` is returned. |

Request body (application/json): `CustomFieldMappingUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | The mapping was updated, or the supplied values already matched and nothing changed. | `CustomFieldMappingResponse` |
| 400 | The request is invalid. One of: - a malformed body, an empty body or source object (nothing to update), a missing `entityMetadata.sourceType`, or a `field` that fails its pattern; - a property that cannot be updated (for example `name`, `category`, `operatorId`) is present; - `entityMetadata.sourceType` does not match the mapping's current `sourceType`, or is not supported for updates; - the new `field` does not resolve to a `number` or `integer` property on the operator's latest active version, or the operator no longer has an active `JSON` version. | object |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 404 | Resource not found | object |
| 409 | The mapping was modified by a concurrent request while this update was being applied. Fetch the mapping and retry. | object |
| 412 | The `If-Match` value does not match the mapping's current `ETag`. | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
| 503 | The operator details needed to validate the update could not be retrieved from Conversational Intelligence. The mapping was not changed; retry after the `Retry-After` interval. | object |

## GET /v3/ControlPlane/ConversationInsights/CustomFieldMappingsCapacity

operationId: `FetchCustomFieldMappingCapacity`

Get custom field mapping capacity for an account

Returns the account's custom measure slot capacity — slots consumed and
remaining. Only the `measure` category is supported for now.

| Response | Description | Body |
|---|---|---|
| 200 | Custom field mapping capacity for the account. | `CustomFieldCapacity` |
| 401 | Unauthorized request | object |
| 403 | Forbidden request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
