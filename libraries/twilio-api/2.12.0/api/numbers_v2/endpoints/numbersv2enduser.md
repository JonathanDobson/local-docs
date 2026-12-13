# Twilio - Numbers 1.0.0 — NumbersV2EndUser

## GET /v2/RegulatoryCompliance/EndUsers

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

## POST /v2/RegulatoryCompliance/EndUsers

operationId: `CreateEndUser`

Create a new End User.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Type` | `end_user_enum_type` | yes |  |
| `Attributes` | object |  | The set of parameters that are the attributes of the End User resource which are derived End User Types. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.end_user` |

## GET /v2/RegulatoryCompliance/EndUsers/{Sid}

operationId: `FetchEndUser`

Fetch specific End User Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the End User resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.end_user` |

## POST /v2/RegulatoryCompliance/EndUsers/{Sid}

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
| 200 | OK | `numbers.v2.regulatory_compliance.end_user` |

## DELETE /v2/RegulatoryCompliance/EndUsers/{Sid}

operationId: `DeleteEndUser`

Delete a specific End User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string created by Twilio to identify the End User resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
