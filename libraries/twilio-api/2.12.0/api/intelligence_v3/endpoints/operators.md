# Twilio Conversational Intelligence API v3 — Operators

## GET /v3/ControlPlane/Operators

operationId: `ListOperators`

Retrieve a list of Operators

Retrieve a list of Operators for the account, including those not attached to an Intelligence Configuration. This request returns both Twilio-authored and custom language operators.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | List of available Language Operators | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## POST /v3/ControlPlane/Operators

operationId: `CreateOperator`

Create an Operator

Create a custom language operator. You can define a reusable, programmable conversational analysis task tailored to your business needs.

Request body (application/json): allOf(`LanguageOperator`, object)

| Response | Description | Body |
|---|---|---|
| 201 | Language Operator resource created. | object |
| 400 | Bad request | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/ControlPlane/Operators/{id}

operationId: `FetchOperator`

Retrieve an Operator

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier (TTID) of the Language Operator. |

| Response | Description | Body |
|---|---|---|
| 200 | A Language Operator resource. | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## PUT /v3/ControlPlane/Operators/{id}

operationId: `UpdateOperator`

Update an Operator

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier (TTID) of the Language Operator. |
| `If-Match` | header | string |  | Current ETag/version required for conditional update |

Request body (application/json): allOf(`LanguageOperator`, object)

| Response | Description | Body |
|---|---|---|
| 200 | Updated Language Operator resource. | object |
| 404 | Resource not found | object |
| 412 | Precondition failed (e.g., ETag mismatch) | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 400 | Bad request | object |
| 500 | Internal server error | object |

## DELETE /v3/ControlPlane/Operators/{id}

operationId: `DeleteOperator`

Delete an Operator

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier (TTID) of the Language Operator. |

| Response | Description | Body |
|---|---|---|
| 204 | Language Operator deleted |  |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/ControlPlane/Operators/{id}/Versions

operationId: `ListOperatorVersions`

Retrieve a list of Operator Versions

Retrieve a paginated list of all versions for a given Language Operator.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier (TTID) of the Language Operator. |
| `pageSize` | query | integer |  | The maximum number of resources to return |
| `pageToken` | query | string |  | Token for pagination |

| Response | Description | Body |
|---|---|---|
| 200 | A paginated list of Operator versions. | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |

## GET /v3/ControlPlane/Operators/{id}/Versions/{version}

operationId: `FetchOperatorVersion`

Retrieve a specific Operator Version

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id` | path | string | yes | The unique identifier (TTID) of the Language Operator. |
| `version` | path | integer | yes | The numeric version number of the Language Operator. |

| Response | Description | Body |
|---|---|---|
| 200 | A specific Language Operator version. | object |
| 404 | Resource not found | object |
| 429 | Too Many requests (rate limit exceeded for request originating from public API) | object |
| 500 | Internal server error | object |
