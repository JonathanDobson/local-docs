# Twilio - Webhooks Configuration 1.0.0 — AuthProfiles

## GET /v1/Webhooks/AuthProfiles

operationId: `ListAuthProfile`

List all AuthProfile resources

Returns a paginated list of AuthProfile summaries. Secrets are never included in list responses.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | List of AuthProfile summaries | `AuthProfileList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## POST /v1/Webhooks/AuthProfiles

operationId: `CreateAuthProfile`

Create a new AuthProfile resource

Creates a new reusable AuthProfile resource for use across multiple Settings.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

Request body (application/json): `PostAuthProfile`

| Response | Description | Body |
|---|---|---|
| 201 | AuthProfile created | `AuthProfile` |
| 400 | Validation error | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 422 | Account has reached maximum Auth resources limit | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v1/Webhooks/AuthProfiles/{authProfileId}

operationId: `FetchAuthProfile`

Get AuthProfile by ID

Returns an AuthProfile resource by its ID. Secrets are never returned in GET responses.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProfileId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | AuthProfile details (secrets NOT included) | `AuthProfile` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | AuthProfile not found or deleted | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PATCH /v1/Webhooks/AuthProfiles/{authProfileId}

operationId: `PatchAuthProfile`

Update AuthProfile friendlyName

Updates only the friendlyName field. AuthProfile resources are immutable except for friendlyName.
To change auth configuration (clientId, tokenUrl, etc.), create a new AuthProfile resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProfileId` | path | string | yes |  |

Request body (application/json): `PatchAuthProfile`

| Response | Description | Body |
|---|---|---|
| 200 | AuthProfile friendlyName updated | `AuthProfile` |
| 400 | Validation error (friendlyName exceeds maximum length) | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | AuthProfile not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## DELETE /v1/Webhooks/AuthProfiles/{authProfileId}

operationId: `DeleteAuthProfile`

Delete AuthProfile (hard delete)

Permanently deletes the AuthProfile resource.
Returns 409 Conflict if the AuthProfile is still referenced by any Settings resource.

**409 Resolution:**
1. List dependencies: `GET /Settings?authProfileId={id}`
2. Delete/update them
3. Retry deletion

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `authProfileId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | AuthProfile deleted successfully |  |
| 404 | AuthProfile not found | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 409 | AuthProfile is still referenced by Settings resources | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
