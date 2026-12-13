# Twilio - Conversations 1.0.0 — schemas

## configuration_address_enum_auto_creation_type

Type: string enum: webhook, studio, default

## configuration_address_enum_method

Type: string enum: get, post

## configuration_address_enum_type

Type of Address, value can be `whatsapp` or `sms`.

Type: string enum: sms, whatsapp, messenger, gbm, email, rcs, apple, chat

## configuration_webhook_enum_method

The HTTP method to be used when sending a webhook request.

Type: string enum: GET, POST

## configuration_webhook_enum_target

The routing target of the webhook. Can be ordinary or route internally to Flex

Type: string enum: webhook, flex

## conversation_enum_state

Current state of this conversation. Can be either `initializing`, `active`, `inactive` or `closed` and defaults to `active`

Type: string enum: initializing, inactive, active, closed

## conversation_enum_webhook_enabled_type

Type: string enum: true, false

## conversation_message_enum_order_type

Type: string enum: asc, desc

## conversation_message_enum_webhook_enabled_type

Type: string enum: true, false

## conversation_message_receipt_enum_delivery_status

The message delivery status, can be `read`, `failed`, `delivered`, `undelivered`, `sent` or null.

Type: string enum: read, failed, delivered, undelivered, sent

## conversation_participant_enum_webhook_enabled_type

Type: string enum: true, false

## conversation_scoped_webhook_enum_method

Type: string enum: get, post

## conversation_scoped_webhook_enum_target

The target of this webhook: `webhook`, `studio`, `trigger`

Type: string enum: webhook, trigger, studio

## conversation_webhook_enum_method

The HTTP method to be used when sending a webhook request.

Type: string enum: GET, POST

## conversation_webhook_enum_target

The routing target of the webhook. Can be ordinary or route internally to Flex

Type: string enum: webhook, flex

## conversation_with_participants_enum_state

Current state of this conversation. Can be either `initializing`, `active`, `inactive` or `closed` and defaults to `active`

Type: string enum: initializing, inactive, active, closed

## conversation_with_participants_enum_webhook_enabled_type

Type: string enum: true, false

## conversations.v1.configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this configuration. |
| `default_chat_service_sid` | string |  | The SID of the default [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) used when creating a conversation. |
| `default_messaging_service_sid` | string |  | The SID of the default [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) used when creating a conversation. |
| `default_inactive_timer` | string |  | Default ISO8601 duration when conversation will be switched to `inactive` state. Minimum value for this timer is 1 minute. |
| `default_closed_timer` | string |  | Default ISO8601 duration when conversation will be switched to `closed` state. Minimum value for this timer is 10 minutes. |
| `url` | string (uri) |  | An absolute API resource URL for this global configuration. |
| `links` | object (uri-map) |  | Contains absolute API resource URLs to access the webhook and default service configurations. |

## conversations.v1.configuration.configuration_webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `method` | `configuration_webhook_enum_method` |  |  |
| `filters` | array of string |  | The list of webhook event triggers that are enabled for this Service: `onMessageAdded`, `onMessageUpdated`, `onMessageRemoved`, `onMessageAdd`, `onMessageUpdate`, `onMessageRemove`, `onConversationUpdated`, `onConversationRemoved`, `onConversationAdd`, `onConversationAdded`, `onConversationRemove`, `onConversationUpdate`, `onConversationStateUpdated`, `onParticipantAdded`, `onParticipantUpdated`, `onParticipantRemoved`, `onParticipantAdd`, `onParticipantRemove`, `onParticipantUpdate`, `onDeliveryUpdated`, `onUserAdded`, `onUserUpdate`, `onUserUpdated` |
| `pre_webhook_url` | string |  | The absolute url the pre-event webhook request should be sent to. |
| `post_webhook_url` | string |  | The absolute url the post-event webhook request should be sent to. |
| `target` | `configuration_webhook_enum_target` |  |  |
| `url` | string (uri) |  | An absolute API resource API resource URL for this webhook. |

## conversations.v1.configuration_address

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) the address belongs to |
| `type` | string |  | Type of Address, value can be `whatsapp` or `sms`. |
| `address` | string |  | The unique address to be configured. The address can be a whatsapp address or phone number |
| `friendly_name` | string |  | The human-readable name of this configuration, limited to 256 characters. Optional. |
| `auto_creation` | object |  | Auto Creation configuration for the address. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `url` | string (uri) |  | An absolute API resource URL for this address configuration. |
| `address_country` | string |  | An ISO 3166-1 alpha-2n country code which the address belongs to. This is currently only applicable to short code addresses. |

## conversations.v1.conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `messaging_service_sid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `state` | `conversation_enum_state` |  |  |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `url` | string (uri) |  | An absolute API resource URL for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participants](https://www.twilio.com/docs/conversations/api/conversation-participant-resource), [messages](https://www.twilio.com/docs/conversations/api/conversation-message-resource) and [webhooks](https://www.twilio.com/docs/conversations/api/conversation-scoped-webhook-resource) of this conversation. |
| `bindings` | object |  |  |

## conversations.v1.conversation.conversation_message

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this message. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `index` | integer |  | The index of the message within the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource). Indices may skip numbers, but will always be in order of when the message was received. |
| `author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `media` | array of |  | An array of objects that describe the Message's media, if the message contains media. Each object contains these fields: `content_type` with the MIME type of the media, `filename` with the name of the media, `sid` with the SID of the Media resource, and `size` with the media object's file size in bytes. If the Message has no media, this value is `null`. |
| `attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `participant_sid` | string |  | The unique ID of messages's author participant. Null in case of `system` sent message. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. |
| `url` | string (uri) |  | An absolute API resource API URL for this message. |
| `delivery` | object |  | An object that contains the summary of delivery statuses for the message to non-chat participants. |
| `links` | object (uri-map) |  | Contains an absolute API resource URL to access the delivery & read receipts of this message. |
| `content_sid` | string |  | The unique ID of the multi-channel [Rich Content](https://www.twilio.com/docs/content) template. |

## conversations.v1.conversation.conversation_message.conversation_message_receipt

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this participant. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `message_sid` | string |  | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to |
| `channel_message_sid` | string |  | A messaging channel-specific identifier for the message delivered to participant e.g. `SMxx` for SMS, `WAxx` for Whatsapp etc. |
| `participant_sid` | string |  | The unique ID of the participant the delivery receipt belongs to. |
| `status` | `conversation_message_receipt_enum_delivery_status` |  |  |
| `error_code` | integer |  | The message [delivery error code](https://www.twilio.com/docs/sms/api/message-resource#delivery-related-errors) for a `failed` status, |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. `null` if the delivery receipt has not been updated. |
| `url` | string (uri) |  | An absolute API resource URL for this delivery receipt. |

## conversations.v1.conversation.conversation_participant

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this participant. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `messaging_binding` | object |  | Information about how this participant exchanges messages with the conversation. A JSON parameter consisting of type and address fields of the participant. |
| `role_sid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `url` | string (uri) |  | An absolute API resource URL for this participant. |
| `last_read_message_index` | integer |  | Index of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |
| `last_read_timestamp` | string |  | Timestamp of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |

## conversations.v1.conversation.conversation_scoped_webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `target` | string |  | The target of this webhook: `webhook`, `studio`, `trigger` |
| `url` | string (uri) |  | An absolute API resource URL for this webhook. |
| `configuration` | object |  | The configuration of this webhook. Is defined based on target. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |

## conversations.v1.conversation_with_participants

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `messaging_service_sid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `state` | `conversation_with_participants_enum_state` |  |  |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participants](https://www.twilio.com/docs/conversations/api/conversation-participant-resource), [messages](https://www.twilio.com/docs/conversations/api/conversation-message-resource) and [webhooks](https://www.twilio.com/docs/conversations/api/conversation-scoped-webhook-resource) of this conversation. |
| `bindings` | object |  |  |
| `url` | string (uri) |  | An absolute API resource URL for this conversation. |

## conversations.v1.credential

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this credential. |
| `friendly_name` | string |  | The human-readable name of this credential, limited to 64 characters. Optional. |
| `type` | `credential_enum_push_type` |  |  |
| `sandbox` | string |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `url` | string (uri) |  | An absolute API resource URL for this credential. |

## conversations.v1.participant_conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `participant_sid` | string |  | The unique ID of the [Participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource). |
| `participant_user_sid` | string |  | The unique string that identifies the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). |
| `participant_identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `participant_messaging_binding` | object |  | Information about how this participant exchanges messages with the conversation. A JSON parameter consisting of type and address fields of the participant. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) this Participant belongs to. |
| `conversation_unique_name` | string |  | An application-defined string that uniquely identifies the Conversation resource. |
| `conversation_friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `conversation_attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `conversation_date_created` | string (date-time) |  | The date that this conversation was created, given in ISO 8601 format. |
| `conversation_date_updated` | string (date-time) |  | The date that this conversation was last updated, given in ISO 8601 format. |
| `conversation_created_by` | string |  | Identity of the creator of this Conversation. |
| `conversation_state` | `participant_conversation_enum_state` |  |  |
| `conversation_timers` | object |  | Timer date values representing state update for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) and [conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) of this conversation. |

## conversations.v1.role

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Role resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Role resource. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Role resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | `role_enum_role_type` |  |  |
| `permissions` | array of string |  | An array of the permissions the role has been granted. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | An absolute API resource URL for this user role. |

## conversations.v1.service

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this service. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `friendly_name` | string |  | The human-readable name of this service, limited to 256 characters. Optional. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `url` | string (uri) |  | An absolute API resource URL for this service. |
| `links` | object (uri-map) |  | Contains absolute API resource URLs to access conversations, users, roles, bindings and configuration of this service. |

## conversations.v1.service.service_binding

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this binding. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Binding resource is associated with. |
| `credential_sid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/conversations/api/credential-resource) for the binding. See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `endpoint` | string |  | The unique endpoint identifier for the Binding. The format of this value depends on the `binding_type`. |
| `identity` | string |  | The application-defined string that uniquely identifies the [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource) within the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource). See [access tokens](https://www.twilio.com/docs/conversations/create-tokens) for more info. |
| `binding_type` | `service_binding_enum_binding_type` |  |  |
| `message_types` | array of string |  | The [Conversation message types](https://www.twilio.com/docs/chat/push-notification-configuration#push-types) the binding is subscribed to. |
| `url` | string (uri) |  | An absolute API resource URL for this binding. |

## conversations.v1.service.service_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `chat_service_sid` | string |  | The unique string that we created to identify the Service configuration resource. |
| `default_conversation_creator_role_sid` | string |  | The conversation-level role assigned to a conversation creator when they join a new conversation. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `default_conversation_role_sid` | string |  | The conversation-level role assigned to users when they are added to a conversation. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `default_chat_service_role_sid` | string |  | The service-level role assigned to users when they are added to the service. See [Conversation Role](https://www.twilio.com/docs/conversations/api/role-resource) for more info about roles. |
| `url` | string (uri) |  | An absolute API resource URL for this service configuration. |
| `links` | object (uri-map) |  | Contains an absolute API resource URL to access the push notifications configuration of this service. |
| `reachability_enabled` | boolean |  | Whether the [Reachability Indicator](https://www.twilio.com/docs/conversations/reachability) is enabled for this Conversations Service. The default is `false`. |

## conversations.v1.service.service_configuration.service_notification

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this configuration. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Configuration applies to. |
| `new_message` | object |  | The Push Notification configuration for New Messages. |
| `added_to_conversation` | object |  | The Push Notification configuration for being added to a Conversation. |
| `removed_from_conversation` | object |  | The Push Notification configuration for being removed from a Conversation. |
| `log_enabled` | boolean |  | Weather the notification logging is enabled. |
| `url` | string (uri) |  | An absolute API resource URL for this configuration. |

## conversations.v1.service.service_configuration.service_webhook_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this service. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `pre_webhook_url` | string (uri) |  | The absolute url the pre-event webhook request should be sent to. |
| `post_webhook_url` | string (uri) |  | The absolute url the post-event webhook request should be sent to. |
| `filters` | array of string |  | The list of events that your configured webhook targets will receive. Events not configured here will not fire. Possible values are `onParticipantAdd`, `onParticipantAdded`, `onDeliveryUpdated`, `onConversationUpdated`, `onConversationRemove`, `onParticipantRemove`, `onConversationUpdate`, `onMessageAdd`, `onMessageRemoved`, `onParticipantUpdated`, `onConversationAdded`, `onMessageAdded`, `onConversationAdd`, `onConversationRemoved`, `onParticipantUpdate`, `onMessageRemove`, `onMessageUpdated`, `onParticipantRemoved`, `onMessageUpdate` or `onConversationStateUpdated`. |
| `method` | `service_webhook_configuration_enum_method` |  |  |
| `url` | string (uri) |  | An absolute API resource URL for this webhook. |

## conversations.v1.service.service_conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `messaging_service_sid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `state` | `service_conversation_enum_state` |  |  |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `url` | string (uri) |  | An absolute API resource URL for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participants](https://www.twilio.com/docs/conversations/api/conversation-participant-resource), [messages](https://www.twilio.com/docs/conversations/api/conversation-message-resource) and [webhooks](https://www.twilio.com/docs/conversations/api/conversation-scoped-webhook-resource) of this conversation. |
| `bindings` | object |  |  |

## conversations.v1.service.service_conversation.service_conversation_message

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this message. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `index` | integer |  | The index of the message within the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource). |
| `author` | string |  | The channel specific identifier of the message's author. Defaults to `system`. |
| `body` | string |  | The content of the message, can be up to 1,600 characters long. |
| `media` | array of |  | An array of objects that describe the Message's media, if the message contains media. Each object contains these fields: `content_type` with the MIME type of the media, `filename` with the name of the media, `sid` with the SID of the Media resource, and `size` with the media object's file size in bytes. If the Message has no media, this value is `null`. |
| `attributes` | string |  | A string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `participant_sid` | string |  | The unique ID of messages's author participant. Null in case of `system` sent message. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. `null` if the message has not been edited. |
| `delivery` | object |  | An object that contains the summary of delivery statuses for the message to non-chat participants. |
| `url` | string (uri) |  | An absolute API resource URL for this message. |
| `links` | object (uri-map) |  | Contains an absolute API resource URL to access the delivery & read receipts of this message. |
| `content_sid` | string |  | The unique ID of the multi-channel [Rich Content](https://www.twilio.com/docs/content) template. |

## conversations.v1.service.service_conversation.service_conversation_message.service_conversation_message_receipt

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this participant. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Message resource is associated with. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this message. |
| `message_sid` | string |  | The SID of the message within a [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) the delivery receipt belongs to |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `channel_message_sid` | string |  | A messaging channel-specific identifier for the message delivered to participant e.g. `SMxx` for SMS, `WAxx` for Whatsapp etc. |
| `participant_sid` | string |  | The unique ID of the participant the delivery receipt belongs to. |
| `status` | `service_conversation_message_receipt_enum_delivery_status` |  |  |
| `error_code` | integer |  | The message [delivery error code](https://www.twilio.com/docs/sms/api/message-resource#delivery-related-errors) for a `failed` status, |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. `null` if the delivery receipt has not been updated. |
| `url` | string (uri) |  | An absolute API resource URL for this delivery receipt. |

## conversations.v1.service.service_conversation.service_conversation_participant

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this participant. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this participant. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the [Conversation SDK](https://www.twilio.com/docs/conversations/sdk-overview) to communicate. Limited to 256 characters. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set `{}` will be returned. |
| `messaging_binding` | object |  | Information about how this participant exchanges messages with the conversation. A JSON parameter consisting of type and address fields of the participant. |
| `role_sid` | string |  | The SID of a conversation-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) to assign to the participant. |
| `date_created` | string (date-time) |  | The date on which this resource was created. |
| `date_updated` | string (date-time) |  | The date on which this resource was last updated. |
| `url` | string (uri) |  | An absolute API resource URL for this participant. |
| `last_read_message_index` | integer |  | Index of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |
| `last_read_timestamp` | string |  | Timestamp of last “read” message in the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for the Participant. |

## conversations.v1.service.service_conversation.service_conversation_scoped_webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Participant resource is associated with. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this webhook. |
| `target` | string |  | The target of this webhook: `webhook`, `studio`, `trigger` |
| `url` | string (uri) |  | An absolute API resource URL for this webhook. |
| `configuration` | object |  | The configuration of this webhook. Is defined based on target. |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |

## conversations.v1.service.service_conversation_with_participants

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `messaging_service_sid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this conversation belongs to. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `state` | `service_conversation_with_participants_enum_state` |  |  |
| `date_created` | string (date-time) |  | The date that this resource was created. |
| `date_updated` | string (date-time) |  | The date that this resource was last updated. |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participants](https://www.twilio.com/docs/conversations/api/conversation-participant-resource), [messages](https://www.twilio.com/docs/conversations/api/conversation-message-resource) and [webhooks](https://www.twilio.com/docs/conversations/api/conversation-scoped-webhook-resource) of this conversation. |
| `bindings` | object |  |  |
| `url` | string (uri) |  | An absolute API resource URL for this conversation. |

## conversations.v1.service.service_participant_conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `participant_sid` | string |  | The unique ID of the [Participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource). |
| `participant_user_sid` | string |  | The unique string that identifies the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). |
| `participant_identity` | string |  | A unique string identifier for the conversation participant as [Conversation User](https://www.twilio.com/docs/conversations/api/user-resource). This parameter is non-null if (and only if) the participant is using the Conversations SDK to communicate. Limited to 256 characters. |
| `participant_messaging_binding` | object |  | Information about how this participant exchanges messages with the conversation. A JSON parameter consisting of type and address fields of the participant. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) this Participant belongs to. |
| `conversation_unique_name` | string |  | An application-defined string that uniquely identifies the Conversation resource. |
| `conversation_friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `conversation_attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `conversation_date_created` | string (date-time) |  | The date that this conversation was created, given in ISO 8601 format. |
| `conversation_date_updated` | string (date-time) |  | The date that this conversation was last updated, given in ISO 8601 format. |
| `conversation_created_by` | string |  | Identity of the creator of this Conversation. |
| `conversation_state` | `service_participant_conversation_enum_state` |  |  |
| `conversation_timers` | object |  | Timer date values representing state update for this conversation. |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) and [conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) of this conversation. |

## conversations.v1.service.service_role

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Role resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Role resource. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the Role resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | `service_role_enum_role_type` |  |  |
| `permissions` | array of string |  | An array of the permissions the role has been granted. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | An absolute API resource URL for this user role. |

## conversations.v1.service.service_user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the User resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the User resource. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the User resource is associated with. |
| `role_sid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) assigned to the user. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource). This value is often a username or an email address, and is case-sensitive. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `is_online` | boolean |  | Whether the User is actively connected to this Conversations Service and online. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, if the User has never been online for this Conversations Service, even if the Service's `reachability_enabled` is `true`. |
| `is_notifiable` | boolean |  | Whether the User has a potentially valid Push Notification registration (APN or GCM) for this Conversations Service. If at least one registration exists, `true`; otherwise `false`. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, and if the User has never had a notification registration, even if the Service's `reachability_enabled` is `true`. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | An absolute API resource URL for this user. |
| `links` | object (uri-map) |  |  |

## conversations.v1.service.service_user.service_user_conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this User Conversation. |
| `unread_messages_count` | integer |  | The number of unread Messages in the Conversation for the Participant. |
| `last_read_message_index` | integer |  | The index of the last Message in the Conversation that the Participant has read. |
| `participant_sid` | string |  | The unique ID of the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) the user conversation belongs to. |
| `user_sid` | string |  | The unique string that identifies the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `conversation_state` | `service_user_conversation_enum_state` |  |  |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `date_created` | string (date-time) |  | The date that this conversation was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this conversation was last updated, given in ISO 8601 format. |
| `created_by` | string |  | Identity of the creator of this Conversation. |
| `notification_level` | `service_user_conversation_enum_notification_level` |  |  |
| `unique_name` | string |  | An application-defined string that uniquely identifies the Conversation resource. It can be used to address the resource in place of the resource's `conversation_sid` in the URL. |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) and [conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) of this conversation. |

## conversations.v1.user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the User resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the User resource. |
| `chat_service_sid` | string |  | The SID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) the User resource is associated with. |
| `role_sid` | string |  | The SID of a service-level [Role](https://www.twilio.com/docs/conversations/api/role-resource) assigned to the user. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource). This value is often a username or an email address, and is case-sensitive. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `attributes` | string |  | The JSON Object string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `is_online` | boolean |  | Whether the User is actively connected to this Conversations Service and online. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, if the User has never been online for this Conversations Service, even if the Service's `reachability_enabled` is `true`. |
| `is_notifiable` | boolean |  | Whether the User has a potentially valid Push Notification registration (APN or GCM) for this Conversations Service. If at least one registration exists, `true`; otherwise `false`. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, and if the User has never had a notification registration, even if the Service's `reachability_enabled` is `true`. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | An absolute API resource URL for this user. |
| `links` | object (uri-map) |  |  |

## conversations.v1.user.user_conversation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique ID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for this conversation. |
| `chat_service_sid` | string |  | The unique ID of the [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) this conversation belongs to. |
| `conversation_sid` | string |  | The unique ID of the [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) for this User Conversation. |
| `unread_messages_count` | integer |  | The number of unread Messages in the Conversation for the Participant. |
| `last_read_message_index` | integer |  | The index of the last Message in the Conversation that the Participant has read. |
| `participant_sid` | string |  | The unique ID of the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) the user conversation belongs to. |
| `user_sid` | string |  | The unique string that identifies the [User resource](https://www.twilio.com/docs/conversations/api/user-resource). |
| `friendly_name` | string |  | The human-readable name of this conversation, limited to 256 characters. Optional. |
| `conversation_state` | `user_conversation_enum_state` |  |  |
| `timers` | object |  | Timer date values representing state update for this conversation. |
| `attributes` | string |  | An optional string metadata field you can use to store any data you wish. The string value must contain structurally valid JSON if specified. **Note** that if the attributes are not set "{}" will be returned. |
| `date_created` | string (date-time) |  | The date that this conversation was created, given in ISO 8601 format. |
| `date_updated` | string (date-time) |  | The date that this conversation was last updated, given in ISO 8601 format. |
| `created_by` | string |  | Identity of the creator of this Conversation. |
| `notification_level` | `user_conversation_enum_notification_level` |  |  |
| `unique_name` | string |  | An application-defined string that uniquely identifies the Conversation resource. It can be used to address the resource in place of the resource's `conversation_sid` in the URL. |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  | Contains absolute URLs to access the [participant](https://www.twilio.com/docs/conversations/api/conversation-participant-resource) and [conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) of this conversation. |

## credential_enum_push_type

The type of push-notification service the credential is for. Can be: `fcm`, `gcm`, or `apn`.

Type: string enum: apn, gcm, fcm

## participant_conversation_enum_state

The current state of this User Conversation. One of `inactive`, `active` or `closed`.

Type: string enum: inactive, active, closed

## role_enum_role_type

The type of role. Can be: `conversation` for [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) roles or `service` for [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) roles.

Type: string enum: conversation, service

## service_binding_enum_binding_type

The push technology to use for the Binding. Can be: `apn`, `gcm`, `fcm`, or `twilsock`.  See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info.

Type: string enum: apn, gcm, fcm, twilsock

## service_conversation_enum_state

Current state of this conversation. Can be either `initializing`, `active`, `inactive` or `closed` and defaults to `active`

Type: string enum: inactive, active, closed, initializing

## service_conversation_enum_webhook_enabled_type

Type: string enum: true, false

## service_conversation_message_enum_order_type

Type: string enum: asc, desc

## service_conversation_message_enum_webhook_enabled_type

Type: string enum: true, false

## service_conversation_message_receipt_enum_delivery_status

The message delivery status, can be `read`, `failed`, `delivered`, `undelivered`, `sent` or null.

Type: string enum: read, failed, delivered, undelivered, sent

## service_conversation_participant_enum_webhook_enabled_type

Type: string enum: true, false

## service_conversation_scoped_webhook_enum_method

Type: string enum: get, post

## service_conversation_scoped_webhook_enum_target

The target of this webhook: `webhook`, `studio`, `trigger`

Type: string enum: webhook, trigger, studio

## service_conversation_with_participants_enum_state

Current state of this conversation. Can be either `initializing`, `active`, `inactive` or `closed` and defaults to `active`

Type: string enum: initializing, inactive, active, closed

## service_conversation_with_participants_enum_webhook_enabled_type

Type: string enum: true, false

## service_participant_conversation_enum_state

The current state of this User Conversation. One of `inactive`, `active` or `closed`.

Type: string enum: inactive, active, closed

## service_role_enum_role_type

The type of role. Can be: `conversation` for [Conversation](https://www.twilio.com/docs/conversations/api/conversation-resource) roles or `service` for [Conversation Service](https://www.twilio.com/docs/conversations/api/service-resource) roles.

Type: string enum: conversation, service

## service_stats_conversations_ratelimitingerrors_enum_source

Source via which the request came from. Can be sdk, api.

Type: string enum: SDK, API

## service_user_conversation_enum_notification_level

The Notification Level of this User Conversation. One of `default` or `muted`.

Type: string enum: default, muted

## service_user_conversation_enum_state

The current state of this User Conversation. One of `inactive`, `active` or `closed`.

Type: string enum: inactive, active, closed

## service_user_enum_webhook_enabled_type

Type: string enum: true, false

## service_webhook_configuration_enum_method

The HTTP method to be used when sending a webhook request. One of `GET` or `POST`.

Type: string enum: GET, POST

## stats_twilsock_ratelimitingerrors_enum_source

Source via which the request came from. Can be Twilsock.

Type: string enum: TWILSOCK

## user_conversation_enum_notification_level

The Notification Level of this User Conversation. One of `default` or `muted`.

Type: string enum: default, muted

## user_conversation_enum_state

The current state of this User Conversation. One of `inactive`, `active` or `closed`.

Type: string enum: inactive, active, closed

## user_enum_webhook_enabled_type

Type: string enum: true, false

