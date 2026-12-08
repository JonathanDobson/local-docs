# MongoDB Atlas Administration API 2.0 — Shard Key Analyzer

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/shardKeyAnalyses

operationId: `listGroupClusterShardKeyAnalyses`

Return All Shard Key Analyses for One Cluster

Returns all completed shard key analyses for the specified cluster, newest first. An analysis appears here only once the operation that produced it has succeeded, so attempts that failed or are still running are absent; read the operations sub-resource to see those. MongoDB Cloud retains an analysis for 30 days.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster with the shard key analyses you want to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedShardKeyAnalysisResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/shardKeyAnalyses

operationId: `createGroupClusterShardKeyAnalysis`

Create One Shard Key Analysis for One Cluster

Analyzes how well one candidate shard key would distribute one collection across the shards of the specified cluster. This endpoint accepts the request and returns immediately: the `Location` header carries the URI of the operation that tracks the analysis. Poll that operation until its `status` is terminal, then follow its `resultHref` to read the analysis. MongoDB Cloud validates and authorizes the request before accepting it, so a rejected submission returns a `4xx` status and never an operation in a failed state. A namespace that is well formed but absent cannot be detected before the analysis runs and surfaces as a failed operation.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster that contains the collection to analyze. |

Request body (application/vnd.atlas.2025-03-12+json): `ShardKeyAnalysisRequest`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 409 | Conflict. (`conflict`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/shardKeyAnalyses/operations

operationId: `listGroupClusterShardKeyAnalysisOperations`

Return All Shard Key Analysis Operations for One Cluster

Returns every shard key analysis attempt for the specified cluster, newest first, including attempts that are still running and attempts that failed. Neither of those produces an analysis, so this sub-resource is the only place they appear. MongoDB Cloud retains an operation for 30 days past its terminal state.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `includeCount` | query | boolean |  | Flag that indicates whether MongoDB Cloud calculates the total number of items for the response. When set to `false`, MongoDB Cloud may skip an additional count operation. The response may still include `totalCount` when the count is available without additional calculation. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster with the shard key analysis operations you want to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedShardKeyAnalysisOperationResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/shardKeyAnalyses/operations/{operationId}

operationId: `getGroupClusterShardKeyAnalysisOperation`

Return One Shard Key Analysis Operation for One Cluster

Returns the progress of one shard key analysis for the specified cluster. Poll this resource until `status` reaches a terminal value. On success it carries `resultHref`, the URI of the analysis it created; on failure it carries `error`. While the status is not terminal it carries `retryAfterSeconds`, how long to wait before polling again. MongoDB Cloud retains an operation for 30 days past its terminal state.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster with the shard key analysis operation you want to return. |
| `operationId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the shard key analysis operation to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ShardKeyAnalysisOperationResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/clusters/{clusterName}/shardKeyAnalyses/{analysisId}

operationId: `getGroupClusterShardKeyAnalysis`

Return One Shard Key Analysis for One Cluster

Returns one completed shard key analysis for the specified cluster. This resource exists only once the operation that produced it has succeeded and reports no operation status of its own. MongoDB Cloud retains an analysis for 30 days.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster with the shard key analysis you want to return. |
| `analysisId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the shard key analysis to return. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ShardKeyAnalysisResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
