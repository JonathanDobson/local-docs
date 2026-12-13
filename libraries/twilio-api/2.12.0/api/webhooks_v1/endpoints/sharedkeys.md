# Twilio - Webhooks Configuration 1.0.0 — SharedKeys

## GET /v1/Webhooks/SharedKeys

operationId: `ListSharedKey`

List all SharedKeys

Returns paginated list of SharedKey summaries (secrets never included)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | List of SharedKeys | `SharedKeysList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## POST /v1/Webhooks/SharedKeys

operationId: `CreateSharedKey`

Create a new SharedKey

Creates a new Shared Key for webhook signature validation.

**IMPORTANT**: The `secret` field is ONLY returned in this response and cannot be retrieved later.
Store it securely in your secrets management system.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

Request body (application/json): `PostSharedKey`

| Response | Description | Body |
|---|---|---|
| 201 | SharedKey created (secret included only in this response) | `SharedKeyWithSecret` |
| 400 | Validation error (friendlyName exceeds maximum length). friendlyName itself is optional and defaults to blank. | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 422 | Account has reached maximum SharedKeys limit | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v1/Webhooks/SharedKeys/{sharedKeyId}

operationId: `FetchSharedKey`

Get a SharedKey by ID

Returns a SharedKey by its ID. The secret is never included in GET responses.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sharedKeyId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | SharedKey details (secret not included) | `SharedKey` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | SharedKey not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PATCH /v1/Webhooks/SharedKeys/{sharedKeyId}

operationId: `PatchSharedKey`

Update SharedKey friendlyName

Update SharedKey's friendlyName only. SharedKeys are otherwise immutable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sharedKeyId` | path | string | yes |  |

Request body (application/json): `PatchSharedKey`

| Response | Description | Body |
|---|---|---|
| 200 | SharedKey updated | `SharedKey` |
| 400 | Validation error | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | SharedKey not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## DELETE /v1/Webhooks/SharedKeys/{sharedKeyId}

operationId: `DeleteSharedKey`

Delete SharedKey (hard delete)

Permanently deletes a Shared Key.

The API prevents deletion if any Settings reference this key. Delete the dependent Settings first, then delete the SharedKey.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sharedKeyId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | SharedKey deleted successfully |  |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | SharedKey not found | `TwilioServiceErrorResponse` |
| 409 | SharedKey is still referenced by Settings resources | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
