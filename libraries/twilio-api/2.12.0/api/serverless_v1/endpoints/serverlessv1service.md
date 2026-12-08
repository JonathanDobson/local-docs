# Twilio - Serverless 1.0.0 — ServerlessV1Service

## GET /v1/Services

operationId: `ListService`

Retrieve a list of all Services.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services

operationId: `CreateService`

Create a new Service resource.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | A user-defined string that uniquely identifies the Service resource. It can be used as an alternative to the `sid` in the URL path to address the Service resource. This value must be 50 characters or less in length and be unique. |
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Service resource. It can be a maximum of 255 characters. |
| `IncludeCredentials` | boolean |  | Whether to inject Account credentials into a function invocation context. The default value is `true`. |
| `UiEditable` | boolean |  | Whether the Service's properties and subresources can be edited via the UI. The default value is `false`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service` |

## GET /v1/Services/{Sid}

operationId: `FetchService`

Retrieve a specific Service resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The `sid` or `unique_name` of the Service resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service` |

## POST /v1/Services/{Sid}

operationId: `UpdateService`

Update a specific Service resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The `sid` or `unique_name` of the Service resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `IncludeCredentials` | boolean |  | Whether to inject Account credentials into a function invocation context. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the Service resource. It can be a maximum of 255 characters. |
| `UiEditable` | boolean |  | Whether the Service resource's properties and subresources can be edited via the UI. The default value is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service` |

## DELETE /v1/Services/{Sid}

operationId: `DeleteService`

Delete a Service resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The `sid` or `unique_name` of the Service resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
