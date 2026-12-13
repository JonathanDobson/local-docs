# Twilio - Studio 1.0.0 — StudioV1Flow

## GET /v1/Flows

operationId: `ListFlow`

Retrieve a list of all Flows.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Flows/{Sid}

operationId: `FetchFlow`

Retrieve a specific Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v1.flow` |

## DELETE /v1/Flows/{Sid}

operationId: `DeleteFlow`

Delete a specific Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
