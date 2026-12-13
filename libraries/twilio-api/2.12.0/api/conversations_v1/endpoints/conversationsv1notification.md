# Twilio - Conversations 1.0.0 — ConversationsV1Notification

## GET /v1/Services/{ChatServiceSid}/Configuration/Notifications

operationId: `FetchServiceNotification`

Fetch push notification service settings

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Configuration applies to. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration.service_notification` |

## POST /v1/Services/{ChatServiceSid}/Configuration/Notifications

operationId: `UpdateServiceNotification`

Update push notification service settings

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ChatServiceSid` | path | string | yes | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Configuration applies to. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `LogEnabled` | boolean |  | Weather the notification logging is enabled. |
| `NewMessage.Enabled` | boolean |  | Whether to send a notification when a new message is added to a conversation. The default is `false`. |
| `NewMessage.Template` | string |  | The template to use to create the notification text displayed when a new message is added to a conversation and `new_message.enabled` is `true`. |
| `NewMessage.Sound` | string |  | The name of the sound to play when a new message is added to a conversation and `new_message.enabled` is `true`. |
| `NewMessage.BadgeCountEnabled` | boolean |  | Whether the new message badge is enabled. The default is `false`. |
| `AddedToConversation.Enabled` | boolean |  | Whether to send a notification when a participant is added to a conversation. The default is `false`. |
| `AddedToConversation.Template` | string |  | The template to use to create the notification text displayed when a participant is added to a conversation and `added_to_conversation.enabled` is `true`. |
| `AddedToConversation.Sound` | string |  | The name of the sound to play when a participant is added to a conversation and `added_to_conversation.enabled` is `true`. |
| `RemovedFromConversation.Enabled` | boolean |  | Whether to send a notification to a user when they are removed from a conversation. The default is `false`. |
| `RemovedFromConversation.Template` | string |  | The template to use to create the notification text displayed to a user when they are removed from a conversation and `removed_from_conversation.enabled` is `true`. |
| `RemovedFromConversation.Sound` | string |  | The name of the sound to play to a user when they are removed from a conversation and `removed_from_conversation.enabled` is `true`. |
| `NewMessage.WithMedia.Enabled` | boolean |  | Whether to send a notification when a new message with media/file attachments is added to a conversation. The default is `false`. |
| `NewMessage.WithMedia.Template` | string |  | The template to use to create the notification text displayed when a new message with media/file attachments is added to a conversation and `new_message.attachments.enabled` is `true`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `conversations.v1.service.service_configuration.service_notification` |
