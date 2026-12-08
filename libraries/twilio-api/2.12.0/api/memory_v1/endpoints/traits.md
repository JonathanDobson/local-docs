# Twilio Memory API 1.0 — Traits

## GET /v1/Stores/{storeId}/Profiles/{profileId}/Traits

operationId: `ListProfileTraits`

List Profile Traits

Return a paginated, optionally filtered list of individual traits for a profile (flattened view). This is useful for UIs or tools that need to browse trait metadata (names, groups, timestamps). Use the optional `traitGroups` filter to scope results and the paging parameters to iterate through larger sets.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `storeId` | path | string | yes | A unique Memory Store ID using Twilio Type ID (TTID) format |
| `profileId` | path | string | yes | The unique identifier for the profile using Twilio Type ID (TTID) format. |
| `pageSize` | query | integer |  | The maximum number of items to return per page, maximum of 1000. |
| `pageToken` | query | string |  | The token for the page of results to retrieve. |
| `orderBy` | query | string enum: ASC, DESC |  | Either 'ASC' or 'DESC' to sort results ascending or descending respectively. |
| `traitGroups` | query | string |  | Comma separated list of trait group names to include. |

| Response | Description | Body |
|---|---|---|
| 200 | A list of traits. | object |
| 301 | This resource has moved. (`MovedPermanently`) | object |
| 400 | Bad Request (`BadRequest`) | `TwilioError` |
| 401 | Unauthorized (`Unauthorized`) | `TwilioError` |
| 403 | Forbidden (`Forbidden`) | `TwilioError` |
| 404 | Not Found (`NotFound`) | `TwilioError` |
| 429 | This error indicates that you have sent too many requests to the API. You should retry according to the `Retry-After` response header. (`TooManyRequests`) | `TwilioError` |
| 500 | Internal Server Error (`InternalServerError`) | `TwilioError` |
| 503 | Service Unavailable (`ServiceUnavailable`) | `TwilioError` |
