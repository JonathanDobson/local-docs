# Twilio - Chat 1.0.0 — ChatV1UserChannel

## GET /v1/Services/{ServiceSid}/Users/{UserSid}/Channels

operationId: `ListUserChannel`

List all Channels for a given User.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/api/chat/rest/services) to read the resources from. |
| `UserSid` | path | string | yes | The SID of the [User](https://www.twilio.com/docs/api/chat/rest/users) to read the User Channel resources from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
