# Twilio - Insights 1.0.0 — InsightsV1Setting

## GET /v1/Voice/Settings

operationId: `FetchAccountSettings`

Get the Voice Insights Settings.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SubaccountSid` | query | string |  | The unique SID identifier of the Subaccount. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.account_settings` |

## POST /v1/Voice/Settings

operationId: `UpdateAccountSettings`

Update a specific Voice Insights Setting.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AdvancedFeatures` | boolean |  | A boolean flag to enable Advanced Features for Voice Insights. |
| `VoiceTrace` | boolean |  | A boolean flag to enable Voice Trace. |
| `SubaccountSid` | string |  | The unique SID identifier of the Subaccount. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.account_settings` |
