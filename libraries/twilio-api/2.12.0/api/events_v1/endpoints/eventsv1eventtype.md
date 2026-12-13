# Twilio - Events 1.0.0 — EventsV1EventType

## GET /v1/Types

operationId: `ListEventType`

Retrieve a paginated list of all the available Event Types.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SchemaId` | query | string |  | A string parameter filtering the results to return only the Event Types using a given schema. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Types/{Type}

operationId: `FetchEventType`

Fetch a specific Event Type.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Type` | path | string | yes | A string that uniquely identifies this Event Type. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.event_type` |
