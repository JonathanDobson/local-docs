# Twilio - Conversations 1.0.0 — ConversationsV1Configuration

## GET /v1/Configuration

operationId: `FetchConfiguration`

Fetch the global configuration of conversations on your account

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration` |

## POST /v1/Configuration

operationId: `UpdateConfiguration`

Update the global configuration of conversations on your account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DefaultChatServiceSid` | string |  | The SID of the default [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) to use when creating a conversation. |
| `DefaultMessagingServiceSid` | string |  | The SID of the default [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to use when creating a conversation. |
| `DefaultInactiveTimer` | string |  | Default ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `DefaultClosedTimer` | string |  | Default ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.configuration` |

## GET /v1/Services/{ChatServiceSid}/Configuration

operationId: `FetchServiceConfiguration`

Fetch the configuration of a conversation service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the Service configuration resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration` |

## POST /v1/Services/{ChatServiceSid}/Configuration

operationId: `UpdateServiceConfiguration`

Update configuration settings of a conversation service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the Service configuration resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DefaultConversationCreatorRoleSid` | string |  | The conversation-level role assigned to a conversation creator when they join a new conversation. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `DefaultConversationRoleSid` | string |  | The conversation-level role assigned to users when they are added to a conversation. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `DefaultChatServiceRoleSid` | string |  | The service-level role assigned to users when they are added to the service. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `ReachabilityEnabled` | boolean |  | Whether the [Reachability Indicator](https://www.twilio.com/docs/conversations/reachability) is enabled for this Conversations Service. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration` |
