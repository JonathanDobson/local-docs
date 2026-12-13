# Twilio - Preview 1.0.0 — PreviewWirelessCommand

## GET /wireless/Commands/{Sid}

operationId: `FetchWirelessCommand`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.command` |

## GET /wireless/Commands

operationId: `ListWirelessCommand`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Device` | query | string |  |  |
| `Sim` | query | string |  |  |
| `Status` | query | string |  |  |
| `Direction` | query | string |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /wireless/Commands

operationId: `CreateWirelessCommand`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Command` | string | yes |  |
| `Device` | string |  |  |
| `Sim` | string |  |  |
| `CallbackMethod` | string |  |  |
| `CallbackUrl` | string (uri) |  |  |
| `CommandMode` | string |  |  |
| `IncludeSid` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `preview.wireless.command` |
