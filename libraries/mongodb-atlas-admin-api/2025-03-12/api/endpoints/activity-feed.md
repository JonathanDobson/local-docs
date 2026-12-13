# MongoDB Atlas Administration API 2.0 — Activity Feed

## GET /api/atlas/v2/groups/{groupId}/activityFeed

operationId: `getGroupActivityFeed`

Return Pre-Filtered Activity Feed Link for One Project

Returns a pre-filtered activity feed link for the specified project based on the provided date range and event types. The returned link can be shared and opened to view the activity feed with the same filters applied.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupId` | path | string | yes | Unique 24-hexadecimal digit string that identifies your project. Use the [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all projects to which the authenticated user has access. **NOTE**: Groups and projects are synonymous terms. Your group id is the same as your project id. For existing groups, your group/project id remains the same. The resource and corresponding endpoints use the term groups. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `eventType` | query | array of `EventTypeForNdsGroup` |  | Category of incident recorded at this moment in time. **IMPORTANT**: The complete list of event type values changes frequently. |
| `maxDate` | query | string (date-time) |  | End date and time for events to include in the activity feed link. ISO 8601 timestamp format in UTC. |
| `minDate` | query | string (date-time) |  | Start date and time for events to include in the activity feed link. ISO 8601 timestamp format in UTC. |
| `clusterName` | query | array of string |  | Human-readable label that identifies the cluster. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ActivityFeedLinkResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |

## GET /api/atlas/v2/orgs/{orgId}/activityFeed

operationId: `getOrgActivityFeed`

Return Pre-Filtered Activity Feed Link for One Organization

Returns a pre-filtered activity feed link for the specified organization based on the provided date range and event types. The returned link can be shared and opened to view the activity feed with the same filters applied.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `orgId` | path | string | yes | Unique 24-hexadecimal digit string that identifies the organization that contains your projects. Use the [`/orgs`](#tag/Organizations/operation/listOrganizations) endpoint to retrieve all organizations to which the authenticated user has access. |
| `pretty` | query | boolean |  | Flag that indicates whether the response body should be in the prettyprint format. |
| `eventType` | query | array of `EventTypeForOrg` |  | Category of incident recorded at this moment in time. **IMPORTANT**: The complete list of event type values changes frequently. |
| `maxDate` | query | string (date-time) |  | End date and time for events to include in the activity feed link. ISO 8601 timestamp format in UTC. |
| `minDate` | query | string (date-time) |  | Start date and time for events to include in the activity feed link. ISO 8601 timestamp format in UTC. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ActivityFeedLinkResponse` |
| 400 | Bad Request. (`badRequest`) | `ApiError` |
| 401 | Unauthorized. (`unauthorized`) | `ApiError` |
| 403 | Forbidden. (`forbidden`) | `ApiError` |
| 404 | Not Found. (`notFound`) | `ApiError` |
| 429 | Too Many Requests. (`tooManyRequests`) | `ApiError` |
| 500 | Internal Server Error. (`internalServerError`) | `ApiError` |
