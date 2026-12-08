# Twilio - Studio 1.0.0 — StudioV2Flow

## GET /v2/Flows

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

## POST /v2/Flows

operationId: `CreateFlow`

Create a Flow.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the Flow. |
| `Status` | `flow_enum_status` | yes |  |
| `Definition` | object | yes | JSON representation of flow definition. |
| `CommitMessage` | string |  | Description of change made in the revision. |
| `AuthorSid` | string |  | The SID of the User that created the Flow. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `studio.v2.flow` |

## GET /v2/Flows/{Sid}

operationId: `FetchFlow`

Retrieve a specific Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow` |

## POST /v2/Flows/{Sid}

operationId: `UpdateFlow`

Update a Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to fetch. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `flow_enum_status` | yes |  |
| `FriendlyName` | string |  | The string that you assigned to describe the Flow. |
| `Definition` | object |  | JSON representation of flow definition. |
| `CommitMessage` | string |  | Description of change made in the revision. |
| `AuthorSid` | string |  | The SID of the User that created or last updated the Flow. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `studio.v2.flow` |

## DELETE /v2/Flows/{Sid}

operationId: `DeleteFlow`

Delete a specific Flow.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Flow resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
