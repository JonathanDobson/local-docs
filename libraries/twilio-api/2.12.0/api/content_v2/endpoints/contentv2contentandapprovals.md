# Twilio - Content 1.0.0 — ContentV2ContentAndApprovals

## GET /v2/ContentAndApprovals

operationId: `ListContentAndApprovals`

Retrieve a list of Contents with approval statuses belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `SortByDate` | query | string |  | Whether to sort by ascending or descending date updated |
| `SortByContentName` | query | string |  | Whether to sort by ascending or descending content name |
| `DateCreatedAfter` | query | string (date-time) |  | Filter by >=[date-time] |
| `DateCreatedBefore` | query | string (date-time) |  | Filter by <=[date-time] |
| `ContentName` | query | string |  | Filter by Regex Pattern in content name |
| `Content` | query | string |  | Filter by Regex Pattern in template content |
| `Language` | query | array of string |  | Filter by array of valid language(s) |
| `ContentType` | query | array of string |  | Filter by array of contentType(s) |
| `ChannelEligibility` | query | array of string |  | Filter by array of ChannelEligibility(s), where ChannelEligibility=<channel>:<status> |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
