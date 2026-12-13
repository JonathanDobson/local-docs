# MongoDB Atlas Administration API 2.0 — Limit Description

## GET /api/atlas/v2/defaultGroupLimits

operationId: `listDefaultGroupLimits`

Return Descriptions of User-Configurable Project Limits

Returns a list of all user-configurable, project-level limits, along with a description and their default and maximum values.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedDefaultGroupLimitResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/defaultGroupLimits/{limitName}

operationId: `getDefaultGroupLimit`

Return One User-Configurable Project Limit and Description

Returns the description of one user-configurable, project-level limit, along with its default and maximum values.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `limitName` | path | string enum: MONGODB_USERS, NUM_CLUSTERS, NUM_SERVERLESS_MTMS, NUM_USER_CUSTOM_ROLES, MAX_NETWORK_PERMISSION_ENTRIES, MAX_CROSS_REGION_NETWORK_PERMISSION_ENTRIES, MAX_NODES_PER_PRIVATELINK_REGION, BYTES_PROCESSED_QUERY, BYTES_PROCESSED_DAILY, BYTES_PROCESSED_WEEKLY, BYTES_PROCESSED_MONTHLY, NUM_PRIVATE_SERVICE_CONNECTIONS_PER_REGION_GROUP | yes | Identifies the user-managed limit. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `DefaultGroupLimitResponse` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
