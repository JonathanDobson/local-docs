# Twilio - Ip_messaging 1.0.0 — IpMessagingV1UserChannel

## GET /v1/Services/{ServiceSid}/Users/{UserSid}/Channels

operationId: `ListUserChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes |  |
| `UserSid` | path | string | yes |  |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
