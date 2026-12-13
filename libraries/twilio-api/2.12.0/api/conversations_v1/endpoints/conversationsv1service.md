# Twilio - Conversations 1.0.0 — ConversationsV1Service

## GET /v1/Services

operationId: `ListService`

Retrieve a list of all conversation services on your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 100. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Create a new conversation service on your account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The human-readable name of this service, limited to 256 characters. Optional. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `conversations.v1.service` |

## GET /v1/Services/{Sid}

operationId: `FetchService`

Fetch a conversation service from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

Remove a conversation service with all its nested resources from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
