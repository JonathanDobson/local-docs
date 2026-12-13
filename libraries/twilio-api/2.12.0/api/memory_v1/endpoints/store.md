# Twilio Memory API 1.0 — Store

## GET /v1/ControlPlane/Stores

operationId: `ListStores`

List Memory Stores

Get a list of memory stores for the Twilio account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 100. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |

| Response | Description | Body |
|---|---|---|
| 200 | Memory stores retrieved successfully | `ServiceList` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/ControlPlane/Stores

operationId: `CreateStore`

Create a Memory Store

Create a new Memory Store for the Twilio account. Accounts can have multiple memory stores, up to a maximum limit of 15.
Each memory store will automatically provision other dependent resources as needed, including Conversational Intelligence
capabilities.

Request body (application/json): `ServiceRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Store creation accepted for async processing. Inspect the status URL for progress. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/ControlPlane/Stores/{storeId}

operationId: `FetchStore`

Retrieve a Memory Store.

Retrieve the details of a specific Memory Store by its unique ID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 200 | Memory Store details retrieved successfully | `Store` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/ControlPlane/Stores/{storeId}

operationId: `PatchStore`

Update a Memory Store

Partially update a Memory Store. Only the fields provided in the request body will be updated.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `If-Match` | header | string |  | Allows for optimistic concurrency control by making the request conditional. Server will only act if the resource's current Entity Tag (ETag) matches the one provided, preventing accidental overwrites. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `displayName` | string |  | Provides a unique and addressable name to be assigned to this Store. This name is assigned by the developer and can be used in addition to the ID. It is intended to be human-readable and unique within the account. |
| `description` | string |  | A human readable description of this resource, up to 128 characters. |

| Response | Description | Body |
|---|---|---|
| 202 | Memory Store update request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 412 | Precondition Failed (`PreconditionFailed`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/ControlPlane/Stores/{storeId}

operationId: `DeleteStore`

Delete a Memory Store

Deletes the Memory Store and all associated resources including identity resolution settings, trait groups, profiles, traits, observations, and summaries.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 202 | Memory Store deletion request accepted. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
