# Twilio - Webhooks Configuration 1.0.0 — Settings

## GET /v1/Webhooks/Settings

operationId: `ListSetting`

List all Settings

Returns a paginated list of Setting summaries. Use query parameters to filter by authProfileId or sharedKeyId, or to list Twilio-managed system Settings instead of your own.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |
| `authProfileId` | query | string |  | Filter Settings that reference this AuthProfile ID |
| `sharedKeyId` | query | string |  | Filter Settings that reference this SharedKey ID |
| `type` | query | string enum: CUSTOMER, SYSTEM |  | Whether to list your own Settings or Twilio-managed system Settings. - CUSTOMER (default): Settings created by you - SYSTEM: Twilio-managed Settings, such as the account's default legacy configuration |

| Response | Description | Body |
|---|---|---|
| 200 | List of Settings | `SettingsList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## POST /v1/Webhooks/Settings

operationId: `CreateSetting`

Create a new Setting

Creates an immutable webhook configuration.

### Authentication: Inline vs Shared

**Inline (Recommended):**
- Credentials directly in Setting (source: INLINE)
- Use when: Each Setting has unique credentials

**Shared (Advanced):**
- Multiple Settings share one AuthProfile resource (source: REFERENCE)
- Use when: Centralizing credentials, managing one AuthProfile instead of duplicating across Settings

### Immutability

Settings are immutable (except `friendlyName`, `description`).

**To change configuration:** Create new Setting → Update Rule → Delete old Setting.

This enables safe testing before production cutover.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

Request body (application/json): `PostSetting`

| Response | Description | Body |
|---|---|---|
| 201 | Setting created | `Setting` |
| 400 | Validation error (missing required fields, invalid enum values) | `TwilioServiceErrorResponse` |
| 422 | Referenced resource not found or account limit reached | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v1/Webhooks/Settings/{settingId}

operationId: `FetchSetting`

Get Setting by ID

Returns a Setting by its ID, including full auth, signature, connection, and edge configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `settingId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Setting details | `Setting` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | Setting not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PATCH /v1/Webhooks/Settings/{settingId}

operationId: `PatchSetting`

Update Setting friendlyName and description

Updates only the friendlyName and/or description fields. Settings are immutable except for these fields.
To change configuration (auth, signature, connection, etc.), create a new Setting resource.
Returns 409 Conflict if attempting to modify a system-created Setting.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `settingId` | path | string | yes |  |

Request body (application/json): `PatchSetting`

| Response | Description | Body |
|---|---|---|
| 200 | Setting updated successfully | `Setting` |
| 400 | Validation error (friendlyName or description exceeds maximum length) | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | Setting not found | `TwilioServiceErrorResponse` |
| 409 | Cannot modify or delete system-created Settings | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## DELETE /v1/Webhooks/Settings/{settingId}

operationId: `DeleteSetting`

Delete Setting (hard delete)

Permanently deletes the Setting resource.
Returns 409 Conflict if the Setting is still referenced by any Rule or if it's a system-created Setting.

**409 Resolution:**
1. List dependencies: `GET /Rules?settingId={id}`
2. Delete/update them
3. Retry deletion

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `settingId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Setting deleted successfully |  |
| 404 | Setting not found | `TwilioServiceErrorResponse` |
| 409 | Setting is still referenced by Rules or is a system-created resource | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
