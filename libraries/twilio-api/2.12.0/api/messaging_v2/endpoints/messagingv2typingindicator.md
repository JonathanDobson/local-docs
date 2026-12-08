# Twilio - Messaging 1.0.0 — MessagingV2TypingIndicator

## POST /v2/Indicators/Typing.json

operationId: `CreateTypingIndicator`

Send a typing indicator

Send a typing indicator to notify the recipient that you are composing a message. Currently supported for whatsapp channel only. For WhatsApp, `messageId` is required.

Request body (application/x-www-form-urlencoded): `messaging.v2.whatsapp.typing.indicator`

| Response | Description | Body |
|---|---|---|
| 200 | Typing indicator was successfully sent to the recipient. | object |
