# Twilio - Serverless 1.0.0 — ServerlessV1Deployment

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Deployments

operationId: `ListDeployment`

Retrieve a list of all Deployments.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Deployment resources from. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment used by the Deployment resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Deployments

operationId: `CreateDeployment`

Create a new Deployment.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Deployment resource under. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment for the Deployment. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `BuildSid` | string |  | The SID of the Build for the Deployment. |
| `IsPlugin` | boolean |  | Whether the Deployment is a plugin. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.environment.deployment` |

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Deployments/{Sid}

operationId: `FetchDeployment`

Retrieve a specific Deployment.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Deployment resource from. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment used by the Deployment to fetch. |
| `Sid` | path | string | yes | The SID that identifies the Deployment resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.environment.deployment` |
