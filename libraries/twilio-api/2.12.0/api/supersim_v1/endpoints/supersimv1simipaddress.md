# Twilio - Supersim 1.0.0 — SupersimV1SimIpAddress

## GET /v1/Sims/{SimSid}/IpAddresses

operationId: `ListSimIpAddress`

Retrieve a list of IP Addresses for the given Super SIM.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SimSid` | path | string | yes | The SID of the Super SIM to list IP Addresses for. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
