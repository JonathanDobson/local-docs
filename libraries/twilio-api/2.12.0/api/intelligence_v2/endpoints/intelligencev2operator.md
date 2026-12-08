# Twilio - Intelligence 1.0.0 — IntelligenceV2Operator

## GET /v2/Operators/{Sid}

operationId: `FetchOperator`

Fetch a specific Operator. Works for both Custom and Pre-built Operators.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Operator. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.operator` |

## GET /v2/Operators

operationId: `ListOperator`

Retrieves a list of all Operators for an Account, both Custom and Pre-built.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Availability` | query | `operator_enum_availability` |  | Returns Operators with the provided availability type. Possible values: internal, beta, public, retired. |
| `LanguageCode` | query | string |  | Returns Operators that support the provided language code. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
