# Twilio - Preview 1.0.0 — PreviewWirelessSim

## GET /wireless/Sims/{Sid}

operationId: `FetchWirelessSim`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.sim` |

## POST /wireless/Sims/{Sid}

operationId: `UpdateWirelessSim`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string |  |  |
| `CallbackMethod` | string |  |  |
| `CallbackUrl` | string (uri) |  |  |
| `FriendlyName` | string |  |  |
| `RatePlan` | string |  |  |
| `Status` | string |  |  |
| `CommandsCallbackMethod` | string (http-method) enum: GET, POST |  |  |
| `CommandsCallbackUrl` | string (uri) |  |  |
| `SmsFallbackMethod` | string (http-method) enum: GET, POST |  |  |
| `SmsFallbackUrl` | string (uri) |  |  |
| `SmsMethod` | string (http-method) enum: GET, POST |  |  |
| `SmsUrl` | string (uri) |  |  |
| `VoiceFallbackMethod` | string (http-method) enum: GET, POST |  |  |
| `VoiceFallbackUrl` | string (uri) |  |  |
| `VoiceMethod` | string (http-method) enum: GET, POST |  |  |
| `VoiceUrl` | string (uri) |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.sim` |

## GET /wireless/Sims

operationId: `ListWirelessSim`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | string |  |  |
| `Iccid` | query | string |  |  |
| `RatePlan` | query | string |  |  |
| `EId` | query | string |  |  |
| `SimRegistrationCode` | query | string |  |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
