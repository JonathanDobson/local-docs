# Twilio - Serverless 1.0.0 — ServerlessV1Environment

## GET /v1/Services/{ServiceSid}/Environments

operationId: `ListEnvironment`

Retrieve a list of all environments.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Environment resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Environments

operationId: `CreateEnvironment`

Create a new environment.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Environment resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | A user-defined string that uniquely identifies the Environment resource. It can be a maximum of 100 characters. |
| `DomainSuffix` | string |  | A URL-friendly name that represents the environment and forms part of the domain name. It can be a maximum of 16 characters. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.environment` |

## GET /v1/Services/{ServiceSid}/Environments/{Sid}

operationId: `FetchEnvironment`

Retrieve a specific environment.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Environment resource from. |
| `Sid` | path | string | yes | The SID of the Environment resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.environment` |

## DELETE /v1/Services/{ServiceSid}/Environments/{Sid}

operationId: `DeleteEnvironment`

Delete a specific environment.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to delete the Environment resource from. |
| `Sid` | path | string | yes | The SID of the Environment resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
