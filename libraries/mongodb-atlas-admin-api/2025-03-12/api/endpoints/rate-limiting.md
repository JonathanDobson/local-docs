# MongoDB Atlas Administration API 2.0 — Rate Limiting

## GET /api/atlas/v2/rateLimits

operationId: `listRateLimits`

Return All Rate Limits

Get all rate limits for all v2 Atlas Administration API endpoint sets.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | query | string |  | Unique 24-hexadecimal digit string that identifies the Atlas Project to request rate limits for. When this parameter is provided, only group scoped endpoint sets are returned and the limits returned are applicable to the specified project. The requesting user must have the Project Read Only role for the specified project. |
| `orgId` | query | string |  | Unique 24-hexadecimal digit string that identifies the Atlas Organization to request rate limits for. When this parameter is provided, only organization scoped endpoint sets are returned and the limits returned are applicable to the specified organization. The requesting user must have the Organization Read Only role for the specified organization. |
| `userId` | query | string |  | A string that identifies the Atlas user to request rate limits for. The ID can for example be the Service Account Client ID or the API Public Key. When this parameter is provided, only user scoped endpoint sets are returned and the limits returned are applicable to the specified user. The requesting user must be the same as the specified user. |
| `ipAddress` | query | string |  | An IP address to request rate limits for. When this parameter is provided, only IP scoped endpoint sets are returned and the limits returned are applicable to the specified IP address. The requesting user must have the same IP address as the one provided in the request. |
| `name` | query | string |  | Filters the returned endpoint sets by the provided endpoint set name. Multiple names may be provided, for example `/rateLimits?name=Name1&name=Name2`. For names that use spaces, replace the space with its URL-encoded value (`%20`). |
| `endpointPath` | query | string |  | Filters the returned endpoint sets by the provided endpoint path. Multiple paths may be provided, for example `/rateLimits?endpointPath=%2Fapi%2Fatlas%2Fv2%2Fclusters&endpointPath=%2Fapi%2Fatlas%2Fv2%2Fgroups%2F%7BgroupId%7D%2F`. Replace `/`, `{` and `}` with their URL-encoded values (`%2F`, `%7B` and `%7D` respectively). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedRateLimitEndpointSets` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/rateLimits/{endpointSetId}

operationId: `getRateLimit`

Return One Rate Limit

Get one rate limit endpoint set.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpointSetId` | path | string | yes | The ID of the rate limit endpoint set. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `groupId` | query | string |  | Unique 24-hexadecimal digit string that identifies the Atlas Project to request rate limits for. When this parameter is provided, the limits returned are applicable to the specified project. The requesting user must have the Project Read Only role for the specified project. |
| `orgId` | query | string |  | Unique 24-hexadecimal digit string that identifies the Atlas Organization to request rate limits for. When this parameter is provided, the limits returned are applicable to the specified organization. The requesting user must have the Organization Read Only role for the specified organization. |
| `userId` | query | string |  | A string that identifies the Atlas user to request rate limits for. The ID can for example be the Service Account Client ID or the API Public Key. When this parameter is provided, the limits returned are applicable to the specified user. The requesting user must be the same as the specified user. |
| `ipAddress` | query | string |  | An IP address to request rate limits for. When this parameter is provided, the limits returned are applicable to the specified IP address. The requesting user must have the same IP address as the one provided in the request. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `RateLimitEndpointSetResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
