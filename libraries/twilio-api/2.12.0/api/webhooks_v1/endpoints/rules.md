# Twilio - Webhooks Configuration 1.0.0 — Rules

## GET /v1/Webhooks/Rules

operationId: `ListRule`

List all Rules

Returns paginated list of Rules sorted by evaluation order:
1. exact-match rules (evaluated first, longest match first)
2. prefix-match rules (longest prefix first)
3. default rule (matches all incoming requests when no other rule matches)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Number of items per page (max 100, reflecting the 50-resource account limit per resource type) |
| `pageToken` | query | string |  | Token for pagination |
| `settingId` | query | string |  | Filter Rules that reference this Setting ID |

| Response | Description | Body |
|---|---|---|
| 200 | List of Rules | `RulesList` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## POST /v1/Webhooks/Rules

operationId: `CreateRule`

Create a new Rule (async)

Creates a URL matching rule. Returns immediately after validation, then propagates globally.

### How It Works

**Immediate:**
Request validated → 202 Accepted (with `Operation-Id` header) or 4xx error

**Async (30-60s):**
Propagates globally. Poll `/Operations/{id}` for status (`pending` → `completed`)

### During Propagation

During propagation, matching webhooks may use other rules (e.g., default) until this rule is active.

### Security Restrictions

Default rules (matchType: default) cannot use Basic Authentication. Use OAuth2, Digest, or create specific URL patterns instead.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

Request body (application/json): `PostRule`

| Response | Description | Body |
|---|---|---|
| 202 | Rule creation accepted | `RuleOperationResponse` |
| 400 | Validation error (missing required fields, wildcard in pattern, percentages not summing to 100) | `TwilioServiceErrorResponse` |
| 409 | Rule with same match key already exists | `TwilioServiceErrorResponse` |
| 422 | Referenced Setting not found, security guardrail violation, or account limit reached | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v1/Webhooks/Rules/{ruleId}

operationId: `FetchRule`

Get a Rule by ID

Returns a Rule by its ID, including matchType, match value, and current traffic distribution settings.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ruleId` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Rule details | `Rule` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | Rule not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PATCH /v1/Webhooks/Rules/{ruleId}

operationId: `PatchRule`

Update Rule (async)

Updates rule configuration. Returns 202 Accepted, propagates in 30-60 seconds.

### Gradual Rollout Pattern

Test configuration changes with production traffic before full deployment.

**Strategy:** Gradually shift traffic to new Setting, monitor, increase to 100%.

**Flow:** 90/10 → 50/50 → 0/100 (rollback to 100/0 if issues)

### During Propagation

During propagation (~30-60s), webhooks may use previous or updated config until change is active.

### Use Cases

- **Credential rotation**: Verify new auth works before full cutover
- **Timeout tuning**: Test connection settings with real traffic

### What Can Change

- `friendlyName`, `description`: Metadata
- `settings`: Traffic distribution (percentages must sum to 100)
- `matchType` + its companion value (`prefix` or `value`): changes the rule's match type and value together (async, same 30-60s propagation as any other patch). Returns `409` if the new match key collides with another Rule, same check `POST` runs on create. Patching a Rule to the match config it already has is not a collision.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ruleId` | path | string | yes |  |
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

Request body (application/json): `PatchRule`

| Response | Description | Body |
|---|---|---|
| 202 | Rule update accepted | `RuleOperationResponse` |
| 400 | Validation error (percentages not summing to 100, invalid fields) | `TwilioServiceErrorResponse` |
| 409 | New match key collides with another Rule | `TwilioServiceErrorResponse` |
| 404 | Rule not found | `TwilioServiceErrorResponse` |
| 422 | Referenced Setting not found or security guardrail violation | `TwilioServiceErrorResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |

## DELETE /v1/Webhooks/Rules/{ruleId}

operationId: `DeleteRule`

Delete Rule (hard delete, async)

Permanently deletes a Rule. Returns 202 Accepted; the deletion propagates globally in 30-60 seconds. Poll the returned Operation-Id for completion.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ruleId` | path | string | yes |  |
| `Idempotency-Key` | header | string (uuid) |  | Idempotency key for mutation operations. Must be a UUIDv7 (other UUID versions are rejected with a 400). |

| Response | Description | Body |
|---|---|---|
| 202 | Rule deletion accepted | `RuleOperationResponse` |
| 401 | Authentication failed (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 403 | Authenticated account does not have permission to perform this operation (`Forbidden`) | `TwilioServiceErrorResponse` |
| 429 | Rate limit exceeded (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 404 | Rule not found | `TwilioServiceErrorResponse` |
| 500 | An unexpected server error occurred (`InternalServerError`) | `TwilioServiceErrorResponse` |
