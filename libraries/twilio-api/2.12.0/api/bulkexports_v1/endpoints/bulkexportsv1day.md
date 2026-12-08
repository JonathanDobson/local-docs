# Twilio - Bulkexports 1.0.0 — BulkexportsV1Day

## GET /v1/Exports/{ResourceType}/Days/{Day}

operationId: `FetchDay`

Fetch a specific Day.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |
| `Day` | path | string | yes | The ISO 8601 format date of the resources in the file, for a UTC day |

| Response | Description | Body |
|---|---|---|
| 307 | Temporary Redirect | `bulkexports.v1.export.day-instance` |

## GET /v1/Exports/{ResourceType}/Days

operationId: `ListDay`

Retrieve a list of all Days for a resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ResourceType` | path | string | yes | The type of communication – Messages, Calls, Conferences, and Participants |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 400. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
