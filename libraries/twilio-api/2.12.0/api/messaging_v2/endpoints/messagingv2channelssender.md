# Twilio - Messaging 1.0.0 — MessagingV2ChannelsSender

## GET /v2/Channels/Senders

operationId: `ListChannelsSender`

Retrieve a list of Senders

Retrieve a list of Senders for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Channel` | query | string | yes |  |
| `PageSize` | query | integer (int64) |  | The number of items to return per page. For WhatsApp, the default is `20`. |
| `Page` | query | integer |  | The page index. Use only for client state. |
| `PageToken` | query | string |  | The page token provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Channels/Senders

operationId: `CreateChannelsSender`

Create a Sender

Create a Sender.

Request body (application/json): `messaging.v2.channels_sender.requests.create`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `messaging.v2.channels_sender_response` |

## GET /v2/Channels/Senders/{Sid}

operationId: `FetchChannelsSender`

Retrieve a Sender

Retrieve a Sender.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the sender. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v2.channels_sender_response` |

## POST /v2/Channels/Senders/{Sid}

operationId: `UpdateChannelsSender`

Update a sender's information, including `profile`, `webhook`, and `configuration`.

(WhatsApp only) Update a Sender. You can update a sender's information, including `profile`, `webhook`, and `configuration`. To verify a phone number, set `configuration.verification_code` to the One-time Password (OTP) that you received.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the sender. |

Request body (application/json): `messaging.v2.channels_sender.requests.update`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `messaging.v2.channels_sender_update_response` |

## DELETE /v2/Channels/Senders/{Sid}

operationId: `DeleteChannelsSender`

Delete a Sender

(WhatsApp only) Delete a Sender.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the sender. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
