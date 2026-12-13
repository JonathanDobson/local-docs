# Twilio Memory API 1.0 — TraitGroup

## GET /v1/ControlPlane/Stores/{storeId}/TraitGroups

operationId: `ListTraitGroups`

List Trait Groups

Returns a list of Trait Groups for this Memory Store, with optional traits information.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `includeTraits` | query | boolean |  | Whether to include trait definitions in the response |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 100. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | List of TraitGroups retrieved successfully | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/ControlPlane/Stores/{storeId}/TraitGroups

operationId: `CreateTraitGroup`

Create a Trait Group

Creates a Trait Group with declarative trait schemas for this Memory Store.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): `TraitGroupRequest`

| Response | Description | Body |
|---|---|---|
| 202 | TraitGroup creation request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/ControlPlane/Stores/{storeId}/TraitGroups/{traitGroupName}

operationId: `FetchTraitGroup`

Retrieve a Trait Group

Retrieve a specific Trait Group by its unique name for this Memory Store, with optional traits information.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `traitGroupName` | path | string | yes | A unique Name of the TraitGroup |
| `includeTraits` | query | boolean |  | Whether to include trait definitions in the response |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 100. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | TraitGroup retrieved successfully | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/ControlPlane/Stores/{storeId}/TraitGroups/{traitGroupName}

operationId: `PatchTraitGroup`

Update Trait Group

Partially updates a Trait Group. Only the fields provided in the request body will be updated. For traits:
existing traits with matching keys will be updated, new keys will be added. To remove a trait, set its dataType to
an empty string ("") - this serves as an explicit deletion marker.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `traitGroupName` | path | string | yes | A unique Name of the TraitGroup |
| `If-Match` | header | string |  | Allows for optimistic concurrency control by making the request conditional. Server will only act if the resource's current Entity Tag (ETag) matches the one provided, preventing accidental overwrites. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Updated description of the Trait Group |
| `traits` | object |  | Map of traits to add, update, or remove in this Trait Group, where the key is the trait name. - To update/add a trait: provide the complete TraitDefinition object - To remove a trait: set dataType to an empty string ("") |

| Response | Description | Body |
|---|---|---|
| 202 | TraitGroup update request accepted for processing. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/ControlPlane/Stores/{storeId}/TraitGroups/{traitGroupName}

operationId: `DeleteTraitGroup`

Delete a Trait Group

Deletes the Trait Group and all associated Traits from the Memory Store.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `traitGroupName` | path | string | yes | A unique Name of the TraitGroup |

| Response | Description | Body |
|---|---|---|
| 202 | TraitGroup deletion request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 409 | Conflict (`Conflict`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
