# Twilio - Voice 1.0.0 — VoiceV1ConnectionPolicy

## GET /v1/ConnectionPolicies

operationId: `ListConnectionPolicy`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/ConnectionPolicies

operationId: `CreateConnectionPolicy`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.connection_policy` |

## GET /v1/ConnectionPolicies/{Sid}

operationId: `FetchConnectionPolicy`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Connection Policy resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.connection_policy` |

## POST /v1/ConnectionPolicies/{Sid}

operationId: `UpdateConnectionPolicy`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Connection Policy resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.connection_policy` |

## DELETE /v1/ConnectionPolicies/{Sid}

operationId: `DeleteConnectionPolicy`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Connection Policy resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
