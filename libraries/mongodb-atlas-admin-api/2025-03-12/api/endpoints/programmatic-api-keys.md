# MongoDB Atlas Administration API 2.0 — Programmatic API Keys

## GET /api/atlas/v2/groups/{groupId}/apiKeys

operationId: `listGroupApiKeys`

Return All Organization API Keys Assigned to One Project

Returns all organization API keys that you assigned to the specified project. Users with the Project Owner role in the project associated with the API key can use the organization API key to access the resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiApiUserView` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/apiKeys

operationId: `createGroupApiKey`

Create and Assign One Organization API Key to One Project

Creates and assigns the specified organization API key to the specified project. Users with the Project Owner role in the project associated with the API key can use the organization API key to access the resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

Request body (application/vnd.atlas.2023-01-01+json): `CreateAtlasProjectApiKey`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiKeyUserDetails` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/apiKeys/{apiUserId}

operationId: `addGroupApiKey`

Assign One Organization API Key to One Project

Assigns the specified organization API key to the specified project. Users with the Project Owner role in the project associated with the API key can then use the organization API key to access the resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key that you want to assign to one project. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

Request body (application/vnd.atlas.2023-01-01+json): array of `UserAccessRoleAssignment`

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/apiKeys/{apiUserId}

operationId: `updateGroupApiKeyRoles`

Update Organization API Key Roles for One Project

Updates the roles of the organization API key that you specify for the project that you specify. You must specify at least one valid role for the project. The application removes any roles that you do not include in this request if they were previously set in the organization API key that you specify for the project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key that you want to unassign from one project. |

Request body (application/vnd.atlas.2023-01-01+json): `UpdateAtlasProjectApiKey`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiKeyUserDetails` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/apiKeys/{apiUserId}

operationId: `removeGroupApiKey`

Unassign One Organization API Key from One Project

Removes one organization API key from the specified project.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key that you want to unassign from one project. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/apiKeys

operationId: `listOrgApiKeys`

Return All Organization API Keys

Returns all organization API keys for the specified organization. The organization API keys grant programmatic access to an organization. You can't use the API key to log into MongoDB Cloud through the console.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiApiUserView` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/orgs/{orgId}/apiKeys

operationId: `createOrgApiKey`

Create One Organization API Key

Creates one API key for the specified organization. An organization API key grants programmatic access to an organization. You can't use the API key to log into the console.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

Request body (application/vnd.atlas.2023-01-01+json): `CreateAtlasOrganizationApiKey`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiKeyUserDetails` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}

operationId: `getOrgApiKey`

Return One Organization API Key

Returns one organization API key. The organization API keys grant programmatic access to an organization. You can't use the API key to log into MongoDB Cloud through the user interface.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key that you want to update. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiKeyUserDetails` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}

operationId: `updateOrgApiKey`

Update One Organization API Key

Updates one organization API key in the specified organization. The organization API keys  grant programmatic access to an organization.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key you want to update. |

Request body (application/vnd.atlas.2023-01-01+json): `UpdateAtlasOrganizationApiKey`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiKeyUserDetails` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}

operationId: `deleteOrgApiKey`

Remove One Organization API Key

Removes one organization API key from the specified organization. When you remove an API key from an organization, MongoDB Cloud also removes that key from any projects that use that key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}/accessList

operationId: `listOrgApiKeyAccessListEntries`

Return All Access List Entries for One Organization API Key

Returns all access list entries that you configured for the specified organization API key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key for which you want to return access list entries. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiUserAccessListResponseView` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}/accessList

operationId: `createOrgApiKeyAccessListEntry`

Create One Access List Entry for One Organization API Key

Creates the access list entries for the specified organization API key. Resources require all API requests originate from IP addresses on the API access list.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key for which you want to create a new access list entry. |

Request body (application/vnd.atlas.2023-01-01+json): array of `UserAccessListRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiUserAccessListResponseView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}/accessList/{ipAddress}

operationId: `getOrgApiKeyAccessListEntry`

Return One Access List Entry for One Organization API Key

Returns one access list entry for the specified organization API key. Resources require  all API requests originate from IP addresses on the API access list.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `ipAddress` | path | string | yes | One IP address or multiple IP addresses represented as one CIDR block to limit requests to API resources in the specified organization. When adding a CIDR block with a subnet mask, such as 192.0.2.0/24, use the URL-encoded value %2F for the forward slash /. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key for which you want to return access list entries. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `UserAccessListResponse` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/orgs/{orgId}/apiKeys/{apiUserId}/accessList/{ipAddress}

operationId: `deleteOrgApiKeyAccessListEntry`

Remove One Access List Entry for One Organization API Key

Removes the specified access list entry from the specified organization API key. Resources require all API requests originate from the IP addresses on the API access list. In addition, you cannot remove the requesting IP address from the requesting organization API key.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `apiUserId` | path | string | yes | Unique 24-hexadecimal digit string that identifies this organization API key for which you want to remove access list entries. |
| `ipAddress` | path | string | yes | One IP address or multiple IP addresses represented as one CIDR block to limit requests to API resources in the specified organization. When adding a CIDR block with a subnet mask, such as 192.0.2.0/24, use the URL-encoded value %2F for the forward slash /. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
