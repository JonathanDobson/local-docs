# Twilio - Intelligence 1.0.0 — IntelligenceV2CustomOperator

## GET /v2/Operators/Custom

operationId: `ListCustomOperator`

Retrieves a list of all Custom Operators for an Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Availability` | query | `custom_operator_enum_availability` |  | Returns Custom Operators with the provided availability type. Possible values: internal, beta, public, retired. |
| `LanguageCode` | query | string |  | Returns Custom Operators that support the provided language code. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Operators/Custom

operationId: `CreateCustomOperator`

Create a new Custom Operator for the given Account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human readable description of the new Operator, up to 64 characters. |
| `OperatorType` | string | yes | Operator Type for this Operator. References an existing Operator Type resource. |
| `Config` | object | yes | Operator configuration, following the schema defined by the Operator Type. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `intelligence.v2.custom_operator` |

## GET /v2/Operators/Custom/{Sid}

operationId: `FetchCustomOperator`

Fetch a specific Custom Operator.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Custom Operator. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.custom_operator` |

## POST /v2/Operators/Custom/{Sid}

operationId: `UpdateCustomOperator`

Update a specific Custom Operator.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Custom Operator. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A human-readable name of this resource, up to 64 characters. |
| `Config` | object | yes | Operator configuration, following the schema defined by the Operator Type. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `intelligence.v2.custom_operator` |

## DELETE /v2/Operators/Custom/{Sid}

operationId: `DeleteCustomOperator`

Delete a specific Custom Operator.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Custom Operator. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
