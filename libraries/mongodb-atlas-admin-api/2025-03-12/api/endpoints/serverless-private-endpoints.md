# MongoDB Atlas Administration API 2.0 — Serverless Private Endpoints

## GET /api/atlas/v2/groups/{groupId}/privateEndpoint/serverless/instance/{instanceName}/endpoint

operationId: `listGroupPrivateEndpointServerlessInstanceEndpoint`
**DEPRECATED**

Return All Private Endpoints for One Serverless Instance

Returns all private endpoints for one serverless instance. You must have at least the Project Read Only role for the project to successfully call this resource.

This feature does not work for Flex clusters. To continue using Private Endpoints once Serverless is replaced by Flex, please use a Dedicated cluster instead. This endpoint will be sunset on January 22, 2026.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `instanceName` | path | string | yes | Human-readable label that identifies the serverless instance associated with the tenant endpoint. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | array of `ServerlessTenantEndpoint` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/privateEndpoint/serverless/instance/{instanceName}/endpoint

operationId: `createGroupPrivateEndpointServerlessInstanceEndpoint`
**DEPRECATED**

Create One Private Endpoint for One Serverless Instance

Creates one private endpoint for one serverless instance. 

 A new endpoint won't be immediately available after creation.  Read the steps in the linked tutorial for detailed guidance.

This feature does not work for Flex clusters. To continue using Private Endpoints once Serverless is replaced by Flex, please use a Dedicated cluster instead. This endpoint will be sunset on January 22, 2026.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `instanceName` | path | string | yes | Human-readable label that identifies the serverless instance for which the tenant endpoint will be created. |

Request body (application/vnd.atlas.2023-01-01+json): `ServerlessTenantCreateRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ServerlessTenantEndpoint` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/privateEndpoint/serverless/instance/{instanceName}/endpoint/{endpointId}

operationId: `getGroupPrivateEndpointServerlessInstanceEndpoint`
**DEPRECATED**

Return One Private Endpoint for One Serverless Instance

Return one private endpoint for one serverless instance. Identify this endpoint using its unique ID. You must have at least the Project Read Only role for the project to successfully call this resource.

This feature does not work for Flex clusters. To continue using Private Endpoints once Serverless is replaced by Flex, please use a Dedicated cluster instead. This endpoint will be sunset on January 22, 2026.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `instanceName` | path | string | yes | Human-readable label that identifies the serverless instance associated with the tenant endpoint. |
| `endpointId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the tenant endpoint. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ServerlessTenantEndpoint` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/privateEndpoint/serverless/instance/{instanceName}/endpoint/{endpointId}

operationId: `updateGroupPrivateEndpointServerlessInstanceEndpoint`
**DEPRECATED**

Update One Private Endpoint for One Serverless Instance

Updates one private endpoint for one serverless instance. 

This feature does not work for Flex clusters. To continue using Private Endpoints once Serverless is replaced by Flex, please use a Dedicated cluster instead. This endpoint will be sunset on January 22, 2026.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `instanceName` | path | string | yes | Human-readable label that identifies the serverless instance associated with the tenant endpoint that will be updated. |
| `endpointId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the tenant endpoint which will be updated. |

Request body (application/vnd.atlas.2023-01-01+json): `ServerlessTenantEndpointUpdate`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ServerlessTenantEndpoint` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/privateEndpoint/serverless/instance/{instanceName}/endpoint/{endpointId}

operationId: `deleteGroupPrivateEndpointServerlessInstanceEndpoint`
**DEPRECATED**

Remove One Private Endpoint for One Serverless Instance

Remove one private endpoint from one serverless instance. 

This feature does not work for Flex clusters. To continue using Private Endpoints once Serverless is replaced by Flex, please use a Dedicated cluster instead. This endpoint will be sunset on January 22, 2026.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `instanceName` | path | string | yes | Human-readable label that identifies the serverless instance from which the tenant endpoint will be removed. |
| `endpointId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the tenant endpoint which will be removed. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
