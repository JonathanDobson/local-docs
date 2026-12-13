# MongoDB Atlas Administration API 2.0 — Standby Links

## GET /api/atlas/v2/groups/{groupId}/standbyLinks

operationId: `listGroupStandbyLinks`

Return All Standby Links for One Project

Returns all standby links for the specified project. Each standby link represents a disaster recovery relationship between an active cluster and a standby cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiStandbyLinkResponse` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/standbyLinks

operationId: `createGroupStandbyLink`

Create Standby Link

Creates a disaster recovery standby link between an active cluster and a standby cluster. Both clusters must not already be part of a standby link system and must be single-region clusters.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project containing the clusters. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |

Request body (application/vnd.atlas.preview+json): `ApiStandbyLinkRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Standby link created successfully. | `ApiStandbyLinkResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}

operationId: `getGroupStandbyLink`

Return One Standby Link

Returns detailed information about a specific standby link including status, group ID, and cluster unique IDs.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |

| Response | Description | Body |
|---|---|---|
| 200 | Standby link retrieved successfully. | `ApiStandbyLinkResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## DELETE /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}

operationId: `deleteGroupStandbyLink`

Delete Standby Link

Terminates an existing standby link and converts the active and standby clusters back to regular clusters.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |

| Response | Description | Body |
|---|---|---|
| 204 | Standby link deleted successfully. |  |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}/failovers

operationId: `listGroupStandbyLinkFailovers`

Return All Standby Link Failovers

Returns all failover operations for the specified standby link. Each failover represents a planned or unplanned process to promote a standby cluster to an active cluster.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `envelope` | query | boolean |  | Flag that indicates whether Application wraps the response in an `envelope` JSON object. Some API clients cannot access the HTTP response headers or status code. To remediate this, set envelope=true in the query. Endpoints that return a list of results use the results object as an envelope. Application adds the status parameter to the response body. |
| `itemsPerPage` | query | integer |  | Number of items that the response returns per page. |
| `pageNum` | query | integer |  | Number of the page that displays the current set of the total objects that the response returns. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `PaginatedApiStandbyLinkFailoverResponse` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## POST /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}/failovers

operationId: `createGroupStandbyLinkFailover`

Create Standby Link Failover

Creates a new failover operation to promote a standby cluster or reverse cluster roles. The standby link must be in ACTIVE status to initiate a failover.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |

Request body (application/vnd.atlas.preview+json): `ApiStandbyLinkFailoverRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Failover operation created successfully. | `ApiStandbyLinkFailoverResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
| 503 | Service Unavailable. (`serviceUnavailable`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}/failovers/{failoverId}

operationId: `getGroupStandbyLinkFailover`

Return One Standby Link Failover

Returns the current status and details of a specific failover operation for a standby link.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `failoverId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the failover operation. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |

| Response | Description | Body |
|---|---|---|
| 200 | Failover operation retrieved successfully. | `ApiStandbyLinkFailoverResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/groups/{groupId}/standbyLinks/{standbyLinkId}:inspectFailoverReadiness

operationId: `inspectGroupStandbyLinkFailoverReadiness`

Inspect Failover Readiness for One Standby Link

Returns the failover readiness metrics for the specified standby link in the specified project. The response includes the readiness snapshot identifiers, estimated data loss and failover time values. Use this endpoint to assess potential data loss before triggering an unplanned failover.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the project. |
| `standbyLinkId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the standby link. |
| `envelope` | query | boolean |  | Flag that indicates whether to wrap the response in an envelope. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ApiStandbyLinkFailoverReadinessResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
| 503 | Service Unavailable. (`serviceUnavailable`) | `ApiError` |
