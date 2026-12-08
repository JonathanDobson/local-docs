# Twilio - Trusthub 1.0.0 — TrusthubV1EndUser

## GET /v1/EndUsers

operationId: `ListEndUser`

Retrieve a list of all End User for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/EndUsers

operationId: `CreateEndUser`

Create a new End User.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Type` | string | yes | The type of end user of the Bundle resource - can be `individual` or `business`. |
| `Attributes` | object |  | The set of parameters that are the attributes of the End User resource which are derived End User Types. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.end_user` |

## GET /v1/EndUsers/{Sid}

operationId: `FetchEndUser`

Fetch specific End User Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the End User resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.end_user` |

## POST /v1/EndUsers/{Sid}

operationId: `UpdateEndUser`

Update an existing End User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the End User resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Attributes` | object |  | The set of parameters that are the attributes of the End User resource which are derived End User Types. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.end_user` |

## DELETE /v1/EndUsers/{Sid}

operationId: `DeleteEndUser`

Delete a specific End User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the End User resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
