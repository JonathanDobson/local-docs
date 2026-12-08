# Twilio - Events 1.0.0 — EventsV1Sink

## GET /v1/Sinks/{Sid}

operationId: `FetchSink`

Fetch a specific Sink.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Sink. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.sink` |

## POST /v1/Sinks/{Sid}

operationId: `UpdateSink`

Update a specific Sink

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Sink. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Description` | string | yes | A human readable description for the Sink **This value should not contain PII.** |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `events.v1.sink` |

## DELETE /v1/Sinks/{Sid}

operationId: `DeleteSink`

Delete a specific Sink.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Sink. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Sinks

operationId: `ListSink`

Retrieve a paginated list of Sinks belonging to the account used to make the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InUse` | query | boolean |  | A boolean query parameter filtering the results to return sinks used/not used by a subscription. |
| `Status` | query | string |  | A String query parameter filtering the results by status `initialized`, `validating`, `active` or `failed`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Sinks

operationId: `CreateSink`

Create a new Sink

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Description` | string | yes | A human readable description for the Sink **This value should not contain PII.** |
| `SinkConfiguration` | object | yes | The information required for Twilio to connect to the provided Sink encoded as JSON. |
| `SinkType` | `sink_enum_sink_type` | yes |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `events.v1.sink` |
