# Polar API 2026-10 — files

## GET /v1/files/

operationId: `files:list`

List Files

List files.

**Scopes**: `files:read` `files:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization_id` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by organization ID. |
| `ids` | query | anyOf(string (uuid4), array of string (uuid4), null) |  | Filter by file ID. |
| `page` | query | integer |  | Page number, defaults to 1. |
| `limit` | query | integer |  | Size of a page, defaults to 10. Maximum is 100. |

| Response | Description | Body |
|---|---|---|
| 200 | Successful Response | `ListResource_FileRead_` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/files/

operationId: `files:create`

Create File

Create a file.

**Scopes**: `files:write`

Request body (application/json): `FileCreate`

| Response | Description | Body |
|---|---|---|
| 201 | File created. | `FileUpload` |
| 422 | Validation Error | `HTTPValidationError` |

## POST /v1/files/{id}/uploaded

operationId: `files:uploaded`

Complete File Upload

Complete a file upload.

**Scopes**: `files:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The file ID. |

Request body (application/json): `FileUploadCompleted`

| Response | Description | Body |
|---|---|---|
| 200 | File upload completed. | `FileRead` |
| 403 | You don't have the permission to update this file. | `NotPermitted` |
| 404 | File not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## PATCH /v1/files/{id}

operationId: `files:update`

Update File

Update a file.

**Scopes**: `files:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes | The file ID. |

Request body (application/json): `FilePatch`

| Response | Description | Body |
|---|---|---|
| 200 | File updated. | `FileRead` |
| 403 | You don't have the permission to update this file. | `NotPermitted` |
| 404 | File not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |

## DELETE /v1/files/{id}

operationId: `files:delete`

Delete File

Delete a file.

**Scopes**: `files:write`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string (uuid4) | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | File deleted. |  |
| 403 | You don't have the permission to delete this file. | `NotPermitted` |
| 404 | File not found. | `ResourceNotFound` |
| 422 | Validation Error | `HTTPValidationError` |
