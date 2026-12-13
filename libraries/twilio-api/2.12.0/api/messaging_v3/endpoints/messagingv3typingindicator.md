# Twilio - Messaging 1.0.0 — MessagingV3TypingIndicator

## POST /v3/Indicators/Typing.json

operationId: `CreateV3TypingIndicator`

Send a typing indicator

Send a typing indicator to notify the recipient that you are composing a message. Supported channels: WhatsApp, Apple Messages for Business, RCS. The request body varies by channel — use the `channel` field as the discriminator.

Request body (application/json): `TypingIndicatorRequest`

| Response | Description | Body |
|---|---|---|
| 200 | Typing indicator was successfully sent to the recipient. | object |
| 400 | Invalid request. The request body is missing required fields or contains invalid values. | object |
| 401 | Authentication credentials are missing or invalid. | object |
| 403 | The account is not authorized to send typing indicators for this channel. | object |
| 404 | The requested resource was not found. The channel, sender, or recipient may not exist. | object |
| 429 | Too many requests. The rate limit for typing indicators has been exceeded. | object |
