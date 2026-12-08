# Twilio - Intelligence 1.0.0 — IntelligenceV2OperatorType

## GET /v2/OperatorTypes

operationId: `ListOperatorType`

Retrieves a list of all Operator Types for an Account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `LanguageCode` | query | string |  | Returns Operator Types that support the provided language code. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/OperatorTypes/{Sid}

operationId: `FetchOperatorType`

Fetch a specific Operator Type.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Either a 34 character string that uniquely identifies this Operator Type or the unique name that references an Operator Type. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.operator_type` |
