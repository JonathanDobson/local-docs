# Twilio - Preview 1.0.0 — PreviewWirelessUsage

## GET /wireless/Sims/{SimSid}/Usage

operationId: `FetchWirelessUsage`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SimSid` | path | string | yes |  |
| `End` | query | string |  |  |
| `Start` | query | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `preview.wireless.sim.usage` |
