# Twilio Memory API 1.0 — Profile

## GET /v1/Stores/{storeId}/Profiles/{profileId}

operationId: `FetchProfile`

Get Profile

Retrieve profile traits by profile ID. Use the `traitGroups` query parameter to restrict results to a comma-separated allow list of trait group names. For large sets of traits, prefer using the dedicated `/Traits` endpoint for pagination.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `traitGroups` | query | string |  | Comma separated list of trait group names to include. |

| Response | Description | Body |
|---|---|---|
| 200 | A profile. | `Profile` |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/Stores/{storeId}/Profiles/{profileId}

operationId: `PatchProfileTraits`

Patch Profile

Update or add specific traits to an existing profile. Only the traits provided are added or updated; unspecified traits remain unchanged. Only pre-defined trait groups and traits configured for the memory store can be patched. To remove a trait entirely, set its value to null.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |

Request body (application/json): `ProfilePatch`

| Response | Description | Body |
|---|---|---|
| 202 | Trait patch accepted. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/Stores/{storeId}/Profiles/{profileId}

operationId: `DeleteProfile`

Delete Profile

Asynchronously delete the profile permanently and all associated identifiers and traits. This operation is irreversible. Downstream caches or analytical stores may take time to reflect the deletion. Use cautiously and consider a soft‑delete strategy if regulatory or recovery requirements apply.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |

| Response | Description | Body |
|---|---|---|
| 202 | Profile deletion accepted. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles

operationId: `ListProfiles`

List Profiles

Return a paginated list of profile IDs ordered by most recently created first. Use the optional paging parameters (`pageSize`, `pageToken`, `orderBy`) to control pagination and sorting. This endpoint is optimized for browsing newly created profiles and lightweight lookups where only the identifiers are needed before requesting full profile details.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | A list of profile IDs up to a maximum of 1000. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles

operationId: `CreateProfile`

Create Profile

Create a new profile and set initial traits. The request synchronously resolves identity and either creates a new profile ID or retrieves the associated canonical profile ID based on any provided identifier traits present in the request. The request must contain at least one trait that is promoted to an identifier in its trait group settings. Any additional traits are queued for asynchronous processing.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): `ProfileData`

| Response | Description | Body |
|---|---|---|
| 202 | Profile resolved and accepted for processing. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 409 | Conflict (`Conflict`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PUT /v1/Stores/{storeId}/Profiles/Bulk

operationId: `UpdateProfilesBulk`

Bulk Upsert Profiles

Create or update up to 1000 profiles in a single asynchronous batch. Each profile body follows the same structure as single profile creation. If a profile already exists its traits are merged (new keys added, existing keys overwritten). Large batches may take time to process; the 202 response indicates the batch has been accepted. Monitor downstream telemetry or audit logs to confirm completion.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `profiles` | array of `ProfileData` |  |  |

| Response | Description | Body |
|---|---|---|
| 202 | Profiles batch accepted. | `BulkOperationCreatedResponse` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/Imports

operationId: `ListProfileImportsV2`

Get a list of imports

Retrieve a paginated list of profile import task IDs submitted for this service, ordered by import recency. Use the returned IDs to query individual import status details, and the paging parameters to iterate through larger sets. `orderBy` defaults to `DESC`; omitting `pageSize`/`pageToken` returns a default first page.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | A list of import ids. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles/Imports

operationId: `CreateProfilesImportV2`

Import Profiles

Initiate a profile import by requesting a pre-signed upload URL and an associated `importId`. Upload your CSV to the returned URL (single PUT). Query the import status endpoint to track processing progress. This endpoint creates the import task and allocates resources for subsequent ingestion.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `filename` | string | yes | The name of the file to generate a presigned URL |
| `fileSize` | integer | yes | The size of the file in bytes (1 byte to 100 MiB) |
| `columnMappings` | array of `ColumnMappingItem` | yes | Mappings of CSV header columns to traits' fields |

| Response | Description | Body |
|---|---|---|
| 201 | Import task created. | `ProfileImportCreatedResponse` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/Imports/{importId}

operationId: `FetchProfileImportV2`

Get Import Status

Retrieve the current processing status of a previously submitted bulk import task. Query this endpoint using the `importId` returned from the upload URL request until a terminal state (COMPLETED or FAILED) is reached.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `importId` | path | string | yes | The task identifier for the import process. |

| Response | Description | Body |
|---|---|---|
| 200 | Import Status. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
