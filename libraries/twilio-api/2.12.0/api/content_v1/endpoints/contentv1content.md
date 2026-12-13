# Twilio - Content 1.1.0 — Contentv1Content

## GET /v1/Content/{Sid}

operationId: `FetchContent`

Fetch Content

Fetch a Content resource by its unique Content Sid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Content resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `content.v1.content` |

## PUT /v1/Content/{Sid}

operationId: `UpdateContent`

Update Content

Update a Content resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Content resource to update. |

Request body (application/json): `ContentUpdateRequest`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `content.v1.content` |

## DELETE /v1/Content/{Sid}

operationId: `DeleteContent`

Delete Content

Deletes a Content resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Content resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Content

operationId: `ListContent`

List Contents

Retrieve a list of Contents belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Content

operationId: `CreateContent`

Create Content

Create a Content resource

Request body (application/json): `ContentCreateRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `content.v1.content` |
