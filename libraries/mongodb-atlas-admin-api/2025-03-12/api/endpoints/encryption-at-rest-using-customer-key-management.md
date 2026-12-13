# MongoDB Atlas Administration API 2.0 — Encryption at Rest using Customer Key Management

## GET /api/atlas/v2/groups/{groupId}/encryptionAtRest

operationId: `getGroupEncryptionAtRest`

Return One Configuration for Encryption at Rest Using Customer-Managed Keys for One Project

Returns the configuration for encryption at rest using the keys you manage through your cloud provider. MongoDB Cloud encrypts all storage even if you don't use your own key management.

**LIMITED TO M10 OR GREATER:** MongoDB Cloud limits this feature to dedicated cluster tiers of M10 and greater.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `EncryptionAtRest` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/encryptionAtRest

operationId: `updateGroupEncryptionAtRest`

Update Encryption at Rest Configuration in One Project

Updates the configuration for encryption at rest using the keys you manage through your cloud provider. MongoDB Cloud encrypts all storage even if you don't use your own key management. This feature isn't available for `M0` free clusters, `M2`, `M5`, or serverless clusters.

 After you configure at least one Encryption at Rest using a Customer Key Management provider for the MongoDB Cloud project, Project Owners can enable Encryption at Rest using Customer Key Management for each MongoDB Cloud cluster for which they require encryption. The Encryption at Rest using Customer Key Management provider doesn't have to match the cluster cloud service provider. MongoDB Cloud doesn't automatically rotate user-managed encryption keys. Defer to your preferred Encryption at Rest using Customer Key Management provider's documentation and guidance for best practices on key rotation. MongoDB Cloud automatically creates a 90-day key rotation alert when you configure Encryption at Rest using Customer Key Management using your Key Management in an MongoDB Cloud project. MongoDB Cloud encrypts all storage whether or not you use your own key management.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |

Request body (application/vnd.atlas.2023-01-01+json): `EncryptionAtRest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `EncryptionAtRest` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/encryptionAtRest/{cloudProvider}/privateEndpoints

operationId: `listGroupEncryptionAtRestPrivateEndpoints`

Return Private Endpoints for Encryption at Rest Using Customer Key Management for One Cloud Provider in One Project

Returns the private endpoints of the specified cloud provider for encryption at rest using customer key management.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `cloudProvider` | path | string enum: AZURE, AWS | yes | Human-readable label that identifies the cloud provider for the private endpoints to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiAtlasEARPrivateEndpointView` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/encryptionAtRest/{cloudProvider}/privateEndpoints

operationId: `createGroupEncryptionAtRestPrivateEndpoint`

Create One Private Endpoint for Encryption at Rest Using Customer Key Management for One Cloud Provider in One Project

Creates a private endpoint in the specified region for encryption at rest using customer key management.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `cloudProvider` | path | string enum: AZURE, AWS | yes | Human-readable label that identifies the cloud provider for the private endpoint to create. |

Request body (application/vnd.atlas.2023-01-01+json): `EARPrivateEndpoint`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `EARPrivateEndpoint` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/encryptionAtRest/{cloudProvider}/privateEndpoints/{endpointId}

operationId: `getGroupEncryptionAtRestPrivateEndpoint`

Return One Private Endpoint for Encryption at Rest Using Customer Key Management for One Cloud Provider in One Project

Returns one private endpoint, identified by its ID, for encryption at rest using Customer Key Management.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `cloudProvider` | path | string enum: AZURE, AWS | yes | Human-readable label that identifies the cloud provider of the private endpoint. |
| `endpointId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the private endpoint. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `EARPrivateEndpoint` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/encryptionAtRest/{cloudProvider}/privateEndpoints/{endpointId}

operationId: `requestGroupEncryptionAtRestPrivateEndpointDeletion`

Delete One Private Endpoint for Encryption at Rest Using Customer Key Management for One Cloud Provider from One Project

Deletes one private endpoint, identified by its ID, for encryption at rest using Customer Key Management.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `cloudProvider` | path | string enum: AZURE, AWS | yes | Human-readable label that identifies the cloud provider of the private endpoint to delete. |
| `endpointId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the private endpoint to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
