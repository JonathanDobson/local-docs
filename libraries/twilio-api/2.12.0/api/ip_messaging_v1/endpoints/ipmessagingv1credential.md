# Twilio - Ip_messaging 1.0.0 — IpMessagingV1Credential

## GET /v1/Credentials

operationId: `ListCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Credentials

operationId: `CreateCredential`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `credential_enum_push_service` | yes |  |
| `FriendlyName` | string |  |  |
| `Certificate` | string |  |  |
| `PrivateKey` | string |  |  |
| `Sandbox` | boolean |  |  |
| `ApiKey` | string |  |  |
| `Secret` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v1.credential` |

## GET /v1/Credentials/{Sid}

operationId: `FetchCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.credential` |

## POST /v1/Credentials/{Sid}

operationId: `UpdateCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  |  |
| `Certificate` | string |  |  |
| `PrivateKey` | string |  |  |
| `Sandbox` | boolean |  |  |
| `ApiKey` | string |  |  |
| `Secret` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.credential` |

## DELETE /v1/Credentials/{Sid}

operationId: `DeleteCredential`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
