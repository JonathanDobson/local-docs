# Twilio - Serverless 1.0.0 — ServerlessV1Build

## GET /v1/Services/{ServiceSid}/Builds

operationId: `ListBuild`

Retrieve a list of all Builds.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Build resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Builds

operationId: `CreateBuild`

Create a new Build resource. At least one function version or asset version is required.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Build resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AssetVersions` | array of string |  | The list of Asset Version resource SIDs to include in the Build. |
| `FunctionVersions` | array of string |  | The list of the Function Version resource SIDs to include in the Build. |
| `Dependencies` | string |  | A list of objects that describe the Dependencies included in the Build. Each object contains the `name` and `version` of the dependency. |
| `Runtime` | string |  | The Runtime version that will be used to run the Build resource when it is deployed. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.build` |

## GET /v1/Services/{ServiceSid}/Builds/{Sid}

operationId: `FetchBuild`

Retrieve a specific Build resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Build resource from. |
| `Sid` | path | string | yes | The SID of the Build resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.build` |

## DELETE /v1/Services/{ServiceSid}/Builds/{Sid}

operationId: `DeleteBuild`

Delete a Build resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to delete the Build resource from. |
| `Sid` | path | string | yes | The SID of the Build resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
