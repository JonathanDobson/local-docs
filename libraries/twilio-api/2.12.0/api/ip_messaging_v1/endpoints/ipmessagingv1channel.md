# Twilio - Ip_messaging 1.0.0 — IpMessagingV1Channel

## GET /v1/Services/{ServiceSid}/Channels/{Sid}

operationId: `FetchChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.channel` |

## POST /v1/Services/{ServiceSid}/Channels/{Sid}

operationId: `UpdateChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  |  |
| `UniqueName` | string |  |  |
| `Attributes` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `ip_messaging.v1.service.channel` |

## DELETE /v1/Services/{ServiceSid}/Channels/{Sid}

operationId: `DeleteChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Services/{ServiceSid}/Channels

operationId: `ListChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `Type` | query | array of `channel_enum_channel_type` |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{ServiceSid}/Channels

operationId: `CreateChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  |  |
| `UniqueName` | string |  |  |
| `Attributes` | string |  |  |
| `Type` | `channel_enum_channel_type` |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `ip_messaging.v1.service.channel` |
