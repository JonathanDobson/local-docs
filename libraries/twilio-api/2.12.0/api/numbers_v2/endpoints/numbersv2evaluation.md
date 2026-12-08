# Twilio - Numbers 1.0.0 — NumbersV2Evaluation

## GET /v2/RegulatoryCompliance/Bundles/{BundleSid}/Evaluations

operationId: `ListEvaluation`

Retrieve a list of Evaluations associated to the Bundle resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that identifies the Bundle resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/RegulatoryCompliance/Bundles/{BundleSid}/Evaluations

operationId: `CreateEvaluation`

Creates an evaluation for a bundle

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that identifies the Bundle resource. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v2.regulatory_compliance.bundle.evaluation` |

## GET /v2/RegulatoryCompliance/Bundles/{BundleSid}/Evaluations/{Sid}

operationId: `FetchEvaluation`

Fetch specific Evaluation Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique string that we created to identify the Bundle resource. |
| `Sid` | path | string | yes | The unique string that identifies the Evaluation resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.bundle.evaluation` |
