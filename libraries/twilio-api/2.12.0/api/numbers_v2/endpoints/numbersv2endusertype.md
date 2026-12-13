# Twilio - Numbers 1.0.0 — NumbersV2EndUserType

## GET /v2/RegulatoryCompliance/EndUserTypes

operationId: `ListEndUserType`

Retrieve a list of all End-User Types.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/RegulatoryCompliance/EndUserTypes/{Sid}

operationId: `FetchEndUserType`

Fetch a specific End-User Type Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that identifies the End-User Type resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v2.regulatory_compliance.end_user_type` |
