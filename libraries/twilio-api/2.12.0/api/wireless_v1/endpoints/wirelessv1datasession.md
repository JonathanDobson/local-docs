# Twilio - Wireless 1.0.0 — WirelessV1DataSession

## GET /v1/Sims/{SimSid}/DataSessions

operationId: `ListDataSession`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SimSid` | path | string | yes | The SID of the [Sim resource](https://www.twilio.com/docs/iot/wireless/api/sim-resource) with the Data Sessions to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
