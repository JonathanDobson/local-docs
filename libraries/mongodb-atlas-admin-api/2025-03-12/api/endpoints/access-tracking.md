# MongoDB Atlas Administration API 2.0 — Access Tracking

## GET /api/atlas/v2/groups/{groupId}/dbAccessHistory/clusters/{clusterName}

operationId: `getGroupDbAccessHistoryCluster`

Return Database Access History for One Cluster by Cluster Name

Returns the access logs of one cluster identified by the cluster's name. Access logs contain a list of authentication requests made against your cluster. You can't use this feature on tenant-tier clusters (M0, M2, M5).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `authResult` | query | boolean |  | Flag that indicates whether the response returns the successful authentication attempts only. |
| `clusterName` | path | string | yes | Human-readable label that identifies the cluster. |
| `end` | query | integer (int64) |  | Date and time when to stop retrieving database history. If you specify **end**, you must also specify **start**. This parameter uses UNIX epoch time in milliseconds. |
| `ipAddress` | query | string |  | One Internet Protocol address that attempted to authenticate with the database. |
| `nLogs` | query | integer (int32) |  | Maximum number of lines from the log to return. |
| `start` | query | integer (int64) |  | Date and time when MongoDB Cloud begins retrieving database history. If you specify **start**, you must also specify **end**. This parameter uses UNIX epoch time in milliseconds. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `MongoDBAccessLogsList` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/dbAccessHistory/processes/{hostname}

operationId: `getGroupDbAccessHistoryProcess`

Return Database Access History for One Cluster by Hostname

Returns the access logs of one cluster identified by the cluster's hostname. Access logs contain a list of authentication requests made against your clusters. You can't use this feature on tenant-tier clusters (M0, M2, M5).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `authResult` | query | boolean |  | Flag that indicates whether the response returns the successful authentication attempts only. |
| `end` | query | integer (int64) |  | Date and time when to stop retrieving database history. If you specify **end**, you must also specify **start**. This parameter uses UNIX epoch time in milliseconds. |
| `hostname` | path | string | yes | Fully qualified domain name or IP address of the MongoDB host that stores the log files that you want to download. |
| `ipAddress` | query | string |  | One Internet Protocol address that attempted to authenticate with the database. |
| `nLogs` | query | integer (int32) |  | Maximum number of lines from the log to return. |
| `start` | query | integer (int64) |  | Date and time when MongoDB Cloud begins retrieving database history. If you specify **start**, you must also specify **end**. This parameter uses UNIX epoch time in milliseconds. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `MongoDBAccessLogsList` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
