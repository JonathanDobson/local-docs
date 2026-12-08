# Twilio - Serverless 1.0.0 — ServerlessV1Function

## GET /v1/Services/{ServiceSid}/Functions

operationId: `ListFunction`

Retrieve a list of all Functions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Function resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Functions

operationId: `CreateFunction`

Create a new Function resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Function resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Function resource. It can be a maximum of 255 characters. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.function` |

## GET /v1/Services/{ServiceSid}/Functions/{Sid}

operationId: `FetchFunction`

Retrieve a specific Function resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Function resource from. |
| `Sid` | path | string | yes | The SID of the Function resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.function` |

## POST /v1/Services/{ServiceSid}/Functions/{Sid}

operationId: `UpdateFunction`

Update a specific Function resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to update the Function resource from. |
| `Sid` | path | string | yes | The SID of the Function resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Function resource. It can be a maximum of 255 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.function` |

## DELETE /v1/Services/{ServiceSid}/Functions/{Sid}

operationId: `DeleteFunction`

Delete a Function resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to delete the Function resource from. |
| `Sid` | path | string | yes | The SID of the Function resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
