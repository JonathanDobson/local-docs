# Twilio - Trusthub 1.0.0 — TrusthubV1EndUserType

## GET /v1/EndUserTypes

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

## GET /v1/EndUserTypes/{Sid}

operationId: `FetchEndUserType`

Fetch a specific End-User Type Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that identifies the End-User Type resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.end_user_type` |
