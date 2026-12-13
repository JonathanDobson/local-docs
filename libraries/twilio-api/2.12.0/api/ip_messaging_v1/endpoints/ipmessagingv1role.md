# Twilio - Ip_messaging 1.0.0 — IpMessagingV1Role

## GET /v1/Services/{ServiceSid}/Roles/{Sid}

operationId: `FetchRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.role` |

## POST /v1/Services/{ServiceSid}/Roles/{Sid}

operationId: `UpdateRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Permission` | array of string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.role` |

## DELETE /v1/Services/{ServiceSid}/Roles/{Sid}

operationId: `DeleteRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Roles

operationId: `ListRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Roles

operationId: `CreateRole`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes |  |
| `Type` | `role_enum_role_type` | yes |  |
| `Permission` | array of string | yes |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v1.service.role` |
