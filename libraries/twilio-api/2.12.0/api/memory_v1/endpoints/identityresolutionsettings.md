# Twilio Memory API 1.0 — IdentityResolutionSettings

## GET /v1/ControlPlane/Stores/{storeId}/IdentityResolutionSettings

operationId: `FetchIdentityResolutionSettings`

Retrieve Identity Resolution Settings.

These settings determine how Customer Memory will use identifiers for searching, merging, and resolving profiles. 
> Some settings can only take on their default values and are not yet available to change, but coming soon.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |

| Response | Description | Body |
|---|---|---|
| 200 | Identity resolution settings retrieved successfully | `IdentityResolutionSettings` |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PUT /v1/ControlPlane/Stores/{storeId}/IdentityResolutionSettings

operationId: `UpdateIdentityResolutionSettings`

Update Identity Resolution Settings.

Update the identity resolution settings for this memory store, which
determine how Customer Memory will use identifiers for searching, 
merging, and resolving profiles.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `If-Match` | header | string |  | Allows for optimistic concurrency control by making the request conditional. Server will only act if the resource's current Entity Tag (ETag) matches the one provided, preventing accidental overwrites. |

Request body (application/json): `IdentityResolutionSettingsCore`

| Response | Description | Body |
|---|---|---|
| 202 | Identity Resolution Settings accepted for processing. | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 412 | Precondition Failed (`PreconditionFailed`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
