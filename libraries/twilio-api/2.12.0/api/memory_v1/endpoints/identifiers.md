# Twilio Memory API 1.0 — Identifiers

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Identifiers

operationId: `ListProfileIdentifiers`

List Profile Identifiers

Retrieve all identifier types linked to a profile along with their stored values. Use this to audit which external keys (phone, email, externalId, etc.) are currently associated. Values are returned in the order enforced by each identifier settings `limitPolicy` and reflect any normalization applied by the service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |

| Response | Description | Body |
|---|---|---|
| 200 | A list of identifiers. | object |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## POST /v1/Stores/{storeId}/Profiles/{profileId}/Identifiers

operationId: `CreateProfileIdentifier`

Add Profile Identifier

Asynchronously attach a new identifier value to a profile. When multiple values exist for an `idType`, ordering, limits, and uniqueness checks are enforced by the corresponding identifier settings `limitPolicy` and  reflect any normalization. If the identifier already exists and points to another profile, resolution rules or merge processes may apply. Use the identifier specific endpoint to inspect, update, or remove existing values.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |

Request body (application/json): `Identifier`

| Response | Description | Body |
|---|---|---|
| 202 | Identifier association accepted. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Identifiers/{idType}

operationId: `FetchProfileIdentifier`

Retrieve Profile Identifier

Retrieve all stored values for a specific identifier type on a profile. Values are normalized according to the configured identifier settings and returned in the order determined by its `limitPolicy`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `idType` | path | string | yes | Identifier type configured for the service (for example `email`, `phone`, or `externalId`). |

| Response | Description | Body |
|---|---|---|
| 200 | Identifier values associated with the requested type. | `IdentifierSet` |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## PATCH /v1/Stores/{storeId}/Profiles/{profileId}/Identifiers/{idType}

operationId: `PatchProfileIdentifier`

Modify Profile Identifier

Asynchronously replace one of the stored values associated with the
identifier type on a profile. `newValue` is normalized according to
the configured identifier settings. 

If the new identifier already exists and points to another profile,
merge processes may apply.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `idType` | path | string | yes | Identifier type configured for the service (for example `email`, `phone`, or `externalId`). |

Request body (application/json): `IdentifierUpdate`

| Response | Description | Body |
|---|---|---|
| 202 | Identifier update accepted. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 409 | Conflict (`Conflict`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |

## DELETE /v1/Stores/{storeId}/Profiles/{profileId}/Identifiers/{idType}

operationId: `DeleteProfileIdentifier`

Remove Profile Identifier

Asynchronously remove stored values for the identifier type. The optional `removeAll` query parameter allows bulk removal; otherwise the service selects a single value to delete using the identifier settings `limitPolicy`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `idType` | path | string | yes | Identifier type configured for the service (for example `email`, `phone`, or `externalId`). |
| `removeAll` | query | boolean |  | When true, removes every stored value for the identifier type in a single operation. Defaults to false. |

| Response | Description | Body |
|---|---|---|
| 202 | Identifier removal accepted. | object |
| 308 | This resource has moved. (`PermanentRedirect`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
