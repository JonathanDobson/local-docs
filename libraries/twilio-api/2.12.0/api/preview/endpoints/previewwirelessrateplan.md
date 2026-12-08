# Twilio - Preview 1.0.0 — PreviewWirelessRatePlan

## GET /wireless/RatePlans

operationId: `ListWirelessRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /wireless/RatePlans

operationId: `CreateWirelessRatePlan`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  |  |
| `FriendlyName` | string |  |  |
| `DataEnabled` | boolean |  |  |
| `DataLimit` | integer |  |  |
| `DataMetering` | string |  |  |
| `MessagingEnabled` | boolean |  |  |
| `VoiceEnabled` | boolean |  |  |
| `CommandsEnabled` | boolean |  |  |
| `NationalRoamingEnabled` | boolean |  |  |
| `InternationalRoaming` | array of string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `preview.wireless.rate_plan` |

## GET /wireless/RatePlans/{Sid}

operationId: `FetchWirelessRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.rate_plan` |

## POST /wireless/RatePlans/{Sid}

operationId: `UpdateWirelessRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  |  |
| `FriendlyName` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.rate_plan` |

## DELETE /wireless/RatePlans/{Sid}

operationId: `DeleteWirelessRatePlan`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
