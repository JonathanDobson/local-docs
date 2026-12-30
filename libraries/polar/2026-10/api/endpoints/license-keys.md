# Polar API 2026-10 — license_keys

## GET /v1/license-keys/

operationId: `license_keys:list`

List License Keys

Get license keys connected to the given organization & filters.

**Scopes**: `license_keys:read` `license_keys:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `benefit_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by benefit ID. |
| `status` | query | anyOf(`LicenseKeyStatus`, array of `LicenseKeyStatus`, null) |  | Filter by license key status. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_LicenseKeyRead_` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/license-keys/{id}

operationId: `license_keys:get`

Get License Key

Get a license key.

**Scopes**: `license_keys:read` `license_keys:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyWithActivations` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/license-keys/{id}

operationId: `license_keys:update`

Update License Key

Update a license key.

**Scopes**: `license_keys:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

Request body (application/json): `LicenseKeyUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyRead` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/license-keys/{id}/rotate

operationId: `license_keys:rotate`

Rotate License Key

Rotate a license key.

Generates a new key string for the same license key record. The previous
key string immediately stops validating. Status, usage, limits, expiry,
and activations are preserved.

**Scopes**: `license_keys:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `RotatedLicenseKey` |
| 400 | License key cannot be rotated in its current status. Allowed statuses: disabled, granted. | `RotateNotPermitted` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/license-keys/{id}/activations/{activation_id}

operationId: `license_keys:get_activation`

Get Activation

Get a license key activation.

**Scopes**: `license_keys:read` `license_keys:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |
| `activation_id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyActivationRead` |
| 401 | Not authorized to manage license key. | `Unauthorized` |
| 404 | License key or activation not found, or activation does not belong to the license key. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/license-keys/validate

operationId: `license_keys:validate`

Validate License Key

Validate a license key.

**Scopes**: `license_keys:write`

Request body (application/json): `LicenseKeyValidate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ValidatedLicenseKey` |
| 400 | The requested usage increment exceeds the license key's remaining usage allowance. | `BadRequest` |
| 404 | License key not found, revoked, disabled, or expired, or the supplied activation is missing or does not match, or the conditions, benefit, or customer do not match. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/license-keys/activate

operationId: `license_keys:activate`

Activate License Key

Activate a license key instance.

**Scopes**: `license_keys:write`

Request body (application/json): `LicenseKeyActivate`

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `LicenseKeyActivationCreated` |
| 403 | License key is revoked, disabled, or expired, does not support activations, or has reached its activation limit. Use /validate for licenses without activations. | `NotPermitted` |
| 404 | License key not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/license-keys/deactivate

operationId: `license_keys:deactivate`

Deactivate License Key

Deactivate a license key instance.

**Scopes**: `license_keys:write`

Request body (application/json): `LicenseKeyDeactivate`

| Response | Description | Body |
|---|---|---|
| 204 | License key activation deactivated. |  |
| 404 | License key or activation not found, or activation does not belong to the license key. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
