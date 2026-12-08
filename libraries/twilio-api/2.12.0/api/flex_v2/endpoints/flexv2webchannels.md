# Twilio - Flex 1.0.0 — FlexV2WebChannels

## POST /v2/WebChats

operationId: `CreateWebChannel`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Ui-Version` | header | string |  | The Ui-Version HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AddressSid` | string | yes | The SID of the Conversations Address. See [Address Configuration Resource](https://www.twilio.com/docs/conversations/api/address-configuration-resource) for configuration details. When a conversation is created on the Flex backend, the callback URL will be set to the corresponding Studio Flow SID or webhook URL in your address configuration. |
| `ChatFriendlyName` | string |  | The Conversation's friendly name. See the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource) for an example. |
| `CustomerFriendlyName` | string |  | The Conversation participant's friendly name. See the [Conversation Participant Resource](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) for an example. |
| `PreEngagementData` | string |  | The pre-engagement data. |
| `Identity` | string |  | The Identity of the guest user. See the [Conversation User Resource](https://www.twilio.com/docs/conversations/api/user-resource) for an example. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `flex.v2.web_channel` |
