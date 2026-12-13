# Twilio - Serverless 1.0.0 — ServerlessV1Variable

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Variables

operationId: `ListVariable`

Retrieve a list of all Variables.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Variable resources from. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment with the Variable resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Variables

operationId: `CreateVariable`

Create a new Variable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Variable resource under. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment in which the Variable resource exists. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Key` | string | yes | A string by which the Variable resource can be referenced. It can be a maximum of 128 characters. |
| `Value` | string | yes | A string that contains the actual value of the Variable. It can be a maximum of 450 bytes in size. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.environment.variable` |

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Variables/{Sid}

operationId: `FetchVariable`

Retrieve a specific Variable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Variable resource from. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment with the Variable resource to fetch. |
| `Sid` | path | string | yes | The SID of the Variable resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.environment.variable` |

## POST /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Variables/{Sid}

operationId: `UpdateVariable`

Update a specific Variable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to update the Variable resource under. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment with the Variable resource to update. |
| `Sid` | path | string | yes | The SID of the Variable resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Key` | string |  | A string by which the Variable resource can be referenced. It can be a maximum of 128 characters. |
| `Value` | string |  | A string that contains the actual value of the Variable. It can be a maximum of 450 bytes in size. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.environment.variable` |

## DELETE /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Variables/{Sid}

operationId: `DeleteVariable`

Delete a specific Variable.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to delete the Variable resource from. |
| `EnvironmentSid` | path | string | yes | The SID of the Environment with the Variables to delete. |
| `Sid` | path | string | yes | The SID of the Variable resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
