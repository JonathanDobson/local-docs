# Polar API 2026-10 — benefits

## GET /v1/benefits/

operationId: `benefits:list`

List Benefits

List benefits.

**Scopes**: `benefits:read` `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `type` | query | anyOf(`BenefitType`, array of `BenefitType`, null) |  | Filter by benefit type. |
| `id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by benefit IDs. |
| `exclude_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Exclude benefits with these IDs. |
| `query` | query | anyOf(string, null) |  | Filter by description. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |
| `sorting` | query | anyOf(array of `BenefitSortProperty`, null) |  | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. |
| `metadata` | query | `MetadataQuery` |  | Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_Benefit_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/benefits/

operationId: `benefits:create`

Create Benefit

Create a benefit, for example license keys, file downloads or Discord access.

**Scopes**: `benefits:write`

Request body (application/json): `BenefitCreate`

| Response | Description | Body |
|---|---|---|
| 201 | Benefit created. | `Benefit` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/benefits/{id}

operationId: `benefits:get`

Get Benefit

Get a benefit by ID.

**Scopes**: `benefits:read` `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `Benefit` |
| 404 | Benefit not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/benefits/{id}

operationId: `benefits:update`

Update Benefit

Update a benefit.

**Scopes**: `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

Request body (application/json): anyOf(`BenefitCustomUpdate`, `BenefitDiscordUpdate`, `BenefitGitHubRepositoryUpdate`, `BenefitDownloadablesUpdate`, `BenefitLicenseKeysUpdate`, `BenefitMeterCreditUpdate`, `BenefitFeatureFlagUpdate`, `BenefitSlackSharedChannelUpdate`)

| Response | Description | Body |
|---|---|---|
| 200 | Benefit updated. | `Benefit` |
| 404 | Benefit not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/benefits/{id}

operationId: `benefits:delete`

Delete Benefit

Delete a benefit.

> [!WARNING]
> Every grants associated with the benefit will be revoked.
> Users will lose access to the benefit.

**Scopes**: `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | Benefit deleted. |  |
| 403 | This benefit is not deletable. | `NotPermitted` |
| 404 | Benefit not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/benefits/{id}/files

operationId: `benefits:files`

List Benefit Files

List the downloadable files for a benefit with their download statistics.

**Scopes**: `benefits:read` `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_BenefitDownloadableFile_` |
| 404 | Benefit not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## GET /v1/benefits/{id}/grants

operationId: `benefits:grants`

List Benefit Grants

List the individual grants for a benefit.

It's especially useful to check if a user has been granted a benefit.

**Scopes**: `benefits:read` `benefits:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |
| `is_granted` | query | anyOf(boolean, null) |  | Filter by granted status. If `true`, only granted benefits will be returned. If `false`, only revoked benefits will be returned. |
| `customer_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by customer. |
| `member_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by member. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_BenefitGrant_` |
| 404 | Benefit not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
