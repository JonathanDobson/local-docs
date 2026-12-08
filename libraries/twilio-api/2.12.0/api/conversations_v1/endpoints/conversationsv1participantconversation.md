# Twilio - Conversations 1.0.0 — ConversationsV1ParticipantConversation

## GET /v1/ParticipantConversations

operationId: `ListParticipantConversation`

Retrieve a list of all Conversations that this Participant belongs to by identity or by address. Only one parameter should be specified.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Identity` | query | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `Address` | query | string |  | A unique string identifier for the conversation participant who's not a Conversation User. This parameter could be found in messaging_binding.address field of Participant resource. It should be url-encoded. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Services/{ChatServiceSid}/ParticipantConversations

operationId: `ListServiceParticipantConversation`

Retrieve a list of all Conversations that this Participant belongs to by identity or by address. Only one parameter should be specified.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant Conversations resource is associated with. |
| `Identity` | query | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `Address` | query | string |  | A unique string identifier for the conversation participant who's not a Conversation User. This parameter could be found in messaging_binding.address field of Participant resource. It should be url-encoded. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
