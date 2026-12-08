# Twilio - Serverless 1.0.0 — ServerlessV1Asset

## GET /v1/Services/{ServiceSid}/Assets

operationId: `ListAsset`

Retrieve a list of all Assets.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Asset resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Assets

operationId: `CreateAsset`

Create a new Asset resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to create the Asset resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Asset resource. It can be a maximum of 255 characters. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `serverless.v1.service.asset` |

## GET /v1/Services/{ServiceSid}/Assets/{Sid}

operationId: `FetchAsset`

Retrieve a specific Asset resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Asset resource from. |
| `Sid` | path | string | yes | The SID that identifies the Asset resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.asset` |

## POST /v1/Services/{ServiceSid}/Assets/{Sid}

operationId: `UpdateAsset`

Update a specific Asset resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to update the Asset resource from. |
| `Sid` | path | string | yes | The SID that identifies the Asset resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the Asset resource. It can be a maximum of 255 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.asset` |

## DELETE /v1/Services/{ServiceSid}/Assets/{Sid}

operationId: `DeleteAsset`

Delete an Asset resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to delete the Asset resource from. |
| `Sid` | path | string | yes | The SID that identifies the Asset resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
