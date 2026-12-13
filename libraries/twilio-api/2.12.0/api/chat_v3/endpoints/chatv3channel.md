# Twilio - Chat 1.0.0 — ChatV3Channel

## POST /v3/Services/{ServiceSid}/Channels/{Sid}

operationId: `UpdateChannel`

Update a specific Channel.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Channel. |
| `X-Twilio-Webhook-Enabled` | header | `channel_enum_webhook_enabled_type` |  | The X-Twilio-Webhook-Enabled HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Type` | `channel_enum_channel_type` |  |  |
| `MessagingServiceSid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this channel belongs to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `chat.v3.channel` |
