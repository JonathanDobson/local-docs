# Twilio Conversational Intelligence API v3 — OperatorResults

## GET /v3/OperatorResults

operationId: `ListOperatorResults`

Retrieve a list of OperatorResults

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationId` | query | string |  | Filter Operator Results by attached Conversation `id`. |
| `intelligenceConfigurationId` | query | string |  | Filter Operator Results by Intelligence Configuration `id` used to generate them. |
| `operatorId` | query | string |  | Filter Operator Results by Language Operator `id`. |
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | An array of Operator Results. | object |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/OperatorResults/{operatorResultId}

operationId: `FetchOperatorResult`

Retrieve an OperatorResult

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operatorResultId` | path | string | yes | Operator Result id (TTID) |

| Response | Description | Body |
|---|---|---|
| 200 | Operator Result object. | `OperatorResultsResponseV1` |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## DELETE /v3/OperatorResults/{operatorResultId}

operationId: `DeleteOperatorResult`

Delete an OperatorResult

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `operatorResultId` | path | string | yes | Operator Result id (TTID) |

| Response | Description | Body |
|---|---|---|
| 204 | Operator result deleted successfully |  |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
