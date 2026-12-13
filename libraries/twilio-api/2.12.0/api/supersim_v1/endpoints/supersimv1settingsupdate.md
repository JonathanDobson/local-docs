# Twilio - Supersim 1.0.0 — SupersimV1SettingsUpdate

## GET /v1/SettingsUpdates

operationId: `ListSettingsUpdate`

Retrieve a list of Settings Updates.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sim` | query | string |  | Filter the Settings Updates by a Super SIM's SID or UniqueName. |
| `Status` | query | `settings_update_enum_status` |  | Filter the Settings Updates by status. Can be `scheduled`, `in-progress`, `successful`, or `failed`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
