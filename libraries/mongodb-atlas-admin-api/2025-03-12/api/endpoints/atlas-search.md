# MongoDB Atlas Administration API 2.0 — Atlas Search

## POST /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/fts/indexes

operationId: `createGroupClusterFtsIndex`
**DEPRECATED**

Create One Atlas Search Index

Creates one Atlas Search index on the specified collection. Atlas Search indexes define the fields on which to create the index and the analyzers to use when creating the index. Only clusters running MongoDB v4.2 or later can use Atlas Search.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection on which to create an Atlas Search index. |

Request body (application/vnd.atlas.2023-01-01+json): `ClusterSearchIndex`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ClusterSearchIndex` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/fts/indexes/{databaseName}/{collectionName}

operationId: `listGroupClusterFtsIndex`
**DEPRECATED**

Return All Atlas Search Indexes for One Collection

Returns all Atlas Search indexes on the specified collection. Atlas Search indexes contain the indexed fields and the analyzers used to create the indexes.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |
| `collectionName` | path | string | yes | Name of the collection that contains one or more Atlas Search indexes. |
| `databaseName` | path | string | yes | Human-readable label that identifies the database that contains the collection with one or more Atlas Search indexes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | array of `ClusterSearchIndex` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}

operationId: `getGroupClusterFtsIndex`
**DEPRECATED**

Return One Atlas Search Index

Returns one Atlas Search index in the specified project. You identify this index using its unique ID. Atlas Search index contains the indexed fields and the analyzers used to create the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Application Search [index](https://dochub.mongodb.org/core/index-definitions-fts). Use the [Get All Application Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Application Search indexes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ClusterSearchIndex` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}

operationId: `updateGroupClusterFtsIndex`
**DEPRECATED**

Update One Atlas Search Index

Updates one Atlas Search index that you identified with its unique ID. Atlas Search indexes define the fields on which to create the index and the analyzers to use when creating the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection whose Atlas Search index to update. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Atlas Search [index](https://dochub.mongodb.org/core/index-definitions-fts). Use the [Get All Atlas Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Atlas Search indexes. |

Request body (application/vnd.atlas.2023-01-01+json): `ClusterSearchIndex`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ClusterSearchIndex` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}

operationId: `deleteGroupClusterFtsIndex`
**DEPRECATED**

Remove One Atlas Search Index

Removes one Atlas Search index that you identified with its unique ID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the database and collection with one or more Application Search indexes. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Atlas Search index. Use the [Get All Atlas Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Atlas Search indexes. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/deployment

operationId: `getGroupClusterSearchDeployment`

Return All Search Nodes

Returns the Search Nodes for the specified cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `clusterName` | path | string | yes | Label that identifies the cluster to return the Search Nodes for. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentPreviewResponseView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/deployment

operationId: `createGroupClusterSearchDeployment`

Create Search Nodes

Creates Search Nodes for the specified cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `clusterName` | path | string | yes | Label that identifies the cluster to create Search Nodes for. |

Request body (application/vnd.atlas.2023-01-01+json): `ApiSearchDeploymentRequestView`

Request body (application/vnd.atlas.2024-05-30+json): `ApiSearchDeploymentRequestView`

Request body (application/vnd.atlas.preview+json): `ApiSearchDeploymentRequestView`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiSearchDeploymentResponseView` |
| 201 | Created | `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentPreviewResponseView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/deployment

operationId: `updateGroupClusterSearchDeployment`

Update Search Nodes

Updates the Search Nodes for the specified cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `clusterName` | path | string | yes | Label that identifies the cluster to update the Search Nodes for. |

Request body (application/vnd.atlas.2023-01-01+json): `ApiSearchDeploymentRequestView`

Request body (application/vnd.atlas.2024-05-30+json): `ApiSearchDeploymentRequestView`

Request body (application/vnd.atlas.preview+json): `ApiSearchDeploymentRequestView`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentResponseView`, `ApiSearchDeploymentPreviewResponseView` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/deployment

operationId: `deleteGroupClusterSearchDeployment`

Delete Search Nodes

Deletes the Search Nodes for the specified cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `clusterName` | path | string | yes | Label that identifies the cluster to delete. |

| Response | Description | Body |
|---|---|---|
| 200 | OK |  |
| 204 | No Content | , |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes

operationId: `listGroupClusterSearchIndexes`

Return All Atlas Search Indexes for One Cluster

Returns all Atlas Search indexes on the specified cluster. Atlas Search indexes contain the indexed fields and the analyzers used to create the indexes.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | array of `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
| 503 | Service Unavailable. (`serviceUnavailable`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes

operationId: `createGroupClusterSearchIndex`

Create One Atlas Search Index

Creates one Atlas Search index on the specified collection. Atlas Search indexes define the fields on which to create the index and the analyzers to use when creating the index. Only clusters running MongoDB v4.2 or later can use Atlas Search.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection on which to create an Atlas Search index. |

Request body (application/vnd.atlas.2024-05-30+json): `SearchIndexCreateRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{databaseName}/{collectionName}

operationId: `listGroupClusterSearchIndex`

Return All Atlas Search Indexes for One Collection

Returns all Atlas Search indexes on the specified collection. Atlas Search indexes contain the indexed fields and the analyzers used to create the indexes.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |
| `collectionName` | path | string | yes | Name of the collection that contains one or more Atlas Search indexes. |
| `databaseName` | path | string | yes | Label that identifies the database that contains the collection with one or more Atlas Search indexes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | array of `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
| 503 | Service Unavailable. (`serviceUnavailable`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{databaseName}/{collectionName}/{indexName}

operationId: `getGroupClusterSearchIndexByName`

Return One Atlas Search Index by Name

Returns one Atlas Search index in the specified project. You identify this index using its database, collection and name. Atlas Search index contains the indexed fields and the analyzers used to create the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |
| `collectionName` | path | string | yes | Name of the collection that contains one or more Atlas Search indexes. |
| `databaseName` | path | string | yes | Label that identifies the database that contains the collection with one or more Atlas Search indexes. |
| `indexName` | path | string | yes | Name of the Atlas Search index to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{databaseName}/{collectionName}/{indexName}

operationId: `updateGroupClusterSearchIndexByName`

Update One Atlas Search Index by Name

Updates one Atlas Search index that you identified with its database, collection name, and index name. Atlas Search indexes define the fields on which to create the index and the analyzers to use when creating the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection whose Atlas Search index you want to update. |
| `collectionName` | path | string | yes | Name of the collection that contains one or more Atlas Search indexes. |
| `databaseName` | path | string | yes | Label that identifies the database that contains the collection with one or more Atlas Search indexes. |
| `indexName` | path | string | yes | Name of the Atlas Search index to update. |

Request body (application/vnd.atlas.2024-05-30+json): `SearchIndexUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{databaseName}/{collectionName}/{indexName}

operationId: `deleteGroupClusterSearchIndexByName`

Remove One Atlas Search Index by Name

Removes one Atlas Search index that you identified with its database, collection, and name. This deletion is eventually consistent.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the database and collection with one or more Application Search indexes. |
| `collectionName` | path | string | yes | Name of the collection that contains one or more Atlas Search indexes. |
| `databaseName` | path | string | yes | Label that identifies the database that contains the collection with one or more Atlas Search indexes. |
| `indexName` | path | string | yes | Name of the Atlas Search index to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{indexId}

operationId: `getGroupClusterSearchIndex`

Return One Atlas Search Index by ID

Returns one Atlas Search index in the specified project. You identify this index using its unique ID. Atlas Search index contains the indexed fields and the analyzers used to create the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection with one or more Atlas Search indexes. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Application Search [index](https://dochub.mongodb.org/core/index-definitions-fts). Use the [Get All Application Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Application Search indexes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
| 503 | Service Unavailable. (`serviceUnavailable`) | `ApiError` |

## PATCH /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{indexId}

operationId: `updateGroupClusterSearchIndex`

Update One Atlas Search Index by ID

Updates one Atlas Search index that you identified with its unique ID. Atlas Search indexes define the fields on which to create the index and the analyzers to use when creating the index.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the collection whose Atlas Search index you want to update. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Atlas Search [index](https://dochub.mongodb.org/core/index-definitions-fts). Use the [Get All Atlas Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Atlas Search indexes. |

Request body (application/vnd.atlas.2024-05-30+json): `SearchIndexUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `SearchIndexResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. Atlas Resource Policy details are returned only when an Atlas Resource Policy denies the request. (`forbiddenOrResourcePolicyViolation`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/search/indexes/{indexId}

operationId: `deleteGroupClusterSearchIndex`

Remove One Atlas Search Index by ID

Removes one Atlas Search index that you identified with its unique ID. This deletion is eventually consistent.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Name of the cluster that contains the database and collection with one or more Application Search indexes. |
| `indexId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the Atlas Search index. Use the [Get All Atlas Search Indexes for a Collection API](https://docs.atlas.mongodb.com/reference/api/fts-indexes-get-all/) endpoint to find the IDs of all Atlas Search indexes. |

| Response | Description | Body |
|---|---|---|
| 204 | No Content |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
