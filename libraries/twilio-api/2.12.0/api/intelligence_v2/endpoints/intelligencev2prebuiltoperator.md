# Twilio - Intelligence 1.0.0 — IntelligenceV2PrebuiltOperator

## GET /v2/Operators/PreBuilt/{Sid}

operationId: `FetchPrebuiltOperator`

Fetch a specific Pre-built Operator.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Pre-built Operator. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.prebuilt_operator` |

## GET /v2/Operators/PreBuilt

operationId: `ListPrebuiltOperator`

Retrieves a list of all Pre-built Operators for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Availability` | query | `prebuilt_operator_enum_availability` |  | Returns Pre-built Operators with the provided availability type. Possible values: internal, beta, public, retired. |
| `LanguageCode` | query | string |  | Returns Pre-built Operators that support the provided language code. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
