# Twilio - Chat 1.0.0 — schemas

## binding_enum_binding_type

The push technology to use for the Binding. Can be: `apn`, `gcm`, or `fcm`.  See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info.

Type: string enum: gcm, apn, fcm

## channel_enum_channel_type

The visibility of the channel. Can be: `public` or `private`.

Type: string enum: public, private

## channel_enum_webhook_enabled_type

Type: string enum: true, false

## channel_webhook_enum_method

Type: string enum: GET, POST

## channel_webhook_enum_type

The type of webhook. Can be: `webhook`, `studio`, or `trigger`.

Type: string enum: webhook, trigger, studio

## chat.v2.credential

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Credential resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Credential resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | `credential_enum_push_service` |  |  |
| `sandbox` | string |  | [APN only] Whether to send the credential to sandbox APNs. Can be `true` to send to sandbox APNs or `false` to send to production. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Credential resource. |

## chat.v2.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `default_service_role_sid` | string |  | The service role assigned to users when they are added to the service. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `default_channel_role_sid` | string |  | The channel role assigned to users when they are added to a channel. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `default_channel_creator_role_sid` | string |  | The channel role assigned to a channel creator when they join a new channel. See the [Role resource](https://www.twilio.com/docs/chat/rest/role-resource) for more info about roles. |
| `read_status_enabled` | boolean |  | Whether the [Message Consumption Horizon](https://www.twilio.com/docs/chat/consumption-horizon) feature is enabled. The default is `true`. |
| `reachability_enabled` | boolean |  | Whether the [Reachability Indicator](https://www.twilio.com/docs/chat/reachability-indicator) is enabled for this Service instance. The default is `false`. |
| `typing_indicator_timeout` | integer |  | How long in seconds after a `started typing` event until clients should assume that user is no longer typing, even if no `ended typing` message was received. The default is 5 seconds. |
| `consumption_report_interval` | integer |  | DEPRECATED. The interval in seconds between consumption reports submission batches from client endpoints. |
| `limits` | object |  | An object that describes the limits of the service instance. The `limits` object contains `channel_members` to describe the members/channel limit and `user_channels` to describe the channels/user limit. `channel_members` can be 1,000 or less, with a default of 250. `user_channels` can be 1,000 or less, with a default value of 100. |
| `pre_webhook_url` | string |  | The URL for pre-event webhooks, which are called by using the `webhook_method`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `post_webhook_url` | string |  | The URL for post-event webhooks, which are called by using the `webhook_method`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `webhook_method` | string |  | The HTTP method to use for calls to the `pre_webhook_url` and `post_webhook_url` webhooks. Can be: `POST` or `GET` and the default is `POST`. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `webhook_filters` | array of string |  | The list of webhook events that are enabled for this Service instance. See [Webhook Events](https://www.twilio.com/docs/chat/webhook-events) for more details. |
| `pre_webhook_retry_count` | integer |  | The number of times to retry a call to the `pre_webhook_url` if the request times out (after 5 seconds) or it receives a 429, 503, or 504 HTTP response. Default retry count is 0 times, which means the call won't be retried. |
| `post_webhook_retry_count` | integer |  | The number of times to retry a call to the `post_webhook_url` if the request times out (after 5 seconds) or it receives a 429, 503, or 504 HTTP response. The default is 0, which means the call won't be retried. |
| `notifications` | object |  | The notification configuration for the Service instance. See [Push Notification Configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `media` | object |  | An object that describes the properties of media that the service supports. The object contains the `size_limit_mb` property, which describes the size of the largest media file in MB; and the `compatibility_message` property, which contains the message text to send when a media message does not have any text. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |
| `links` | object (uri-map) |  | The absolute URLs of the Service's [Channels](https://www.twilio.com/docs/chat/channels), [Roles](https://www.twilio.com/docs/chat/rest/role-resource), [Bindings](https://www.twilio.com/docs/chat/rest/binding-resource), and [Users](https://www.twilio.com/docs/chat/rest/user-resource). |

## chat.v2.service.binding

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Binding resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Binding resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Binding resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `endpoint` | string |  | The unique endpoint identifier for the Binding. The format of this value depends on the `binding_type`. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `credential_sid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/chat/rest/credential-resource) for the binding. See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `binding_type` | `binding_enum_binding_type` |  |  |
| `message_types` | array of string |  | The [Programmable Chat message types](https://www.twilio.com/docs/chat/push-notification-configuration#push-types) the binding is subscribed to. |
| `url` | string (uri) |  | The absolute URL of the Binding resource. |
| `links` | object (uri-map) |  | The absolute URLs of the Binding's [User](https://www.twilio.com/docs/chat/rest/user-resource). |

## chat.v2.service.channel

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Channel resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Channel resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Channel resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used to address the resource in place of the resource's `sid` in the URL. |
| `attributes` | string |  | The JSON string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `type` | `channel_enum_channel_type` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `created_by` | string |  | The `identity` of the User that created the channel. If the Channel was created by using the API, the value is `system`. |
| `members_count` | integer |  | The number of Members in the Channel. |
| `messages_count` | integer |  | The number of Messages that have been passed in the Channel. |
| `url` | string (uri) |  | The absolute URL of the Channel resource. |
| `links` | object (uri-map) |  | The absolute URLs of the [Members](https://www.twilio.com/docs/chat/rest/member-resource), [Messages](https://www.twilio.com/docs/chat/rest/message-resource), [Invites](https://www.twilio.com/docs/chat/rest/invite-resource), Webhooks and, if it exists, the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) for the Channel. |

## chat.v2.service.channel.channel_webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Channel Webhook resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Channel Webhook resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Channel Webhook resource is associated with. |
| `channel_sid` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Channel Webhook resource belongs to. |
| `type` | string |  | The type of webhook. Can be: `webhook`, `studio`, or `trigger`. |
| `url` | string (uri) |  | The absolute URL of the Channel Webhook resource. |
| `configuration` | object |  | The JSON string that describes how the channel webhook is configured. The configuration object contains the `url`, `method`, `filters`, and `retry_count` values that are configured by the create and update actions. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## chat.v2.service.channel.invite

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Invite resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Invite resource. |
| `channel_sid` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Invite resource belongs to. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Invite resource is associated with. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `role_sid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) assigned to the resource. |
| `created_by` | string |  | The `identity` of the User that created the invite. |
| `url` | string (uri) |  | The absolute URL of the Invite resource. |

## chat.v2.service.channel.member

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Member resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Member resource. |
| `channel_sid` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Member resource belongs to. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Member resource is associated with. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `role_sid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) assigned to the member. |
| `last_consumed_message_index` | integer |  | The index of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) in the [Channel](https://www.twilio.com/docs/chat/channels) that the Member has read. |
| `last_consumption_timestamp` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) timestamp of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) read event for the Member within the [Channel](https://www.twilio.com/docs/chat/channels). |
| `url` | string (uri) |  | The absolute URL of the Member resource. |
| `attributes` | string |  | The JSON string that stores application-specific data. If attributes have not been set, `{}` is returned. |

## chat.v2.service.channel.message

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Message resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Message resource. |
| `attributes` | string |  | The JSON string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Message resource is associated with. |
| `to` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) that the message was sent to. |
| `channel_sid` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the Message resource belongs to. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `last_updated_by` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the User who last updated the Message, if applicable. |
| `was_edited` | boolean |  | Whether the message has been edited since it was created. |
| `from` | string |  | The [Identity](https://www.twilio.com/docs/chat/identity) of the message's author. The default value is `system`. |
| `body` | string |  | The content of the message. |
| `index` | integer |  | The index of the message within the [Channel](https://www.twilio.com/docs/chat/channels). Indices may skip numbers, but will always be in order of when the message was received. |
| `type` | string |  | The Message type. Can be: `text` or `media`. |
| `media` | object |  | An object that describes the Message's media, if the message contains media. The object contains these fields: `content_type` with the MIME type of the media, `filename` with the name of the media, `sid` with the SID of the Media resource, and `size` with the media object's file size in bytes. If the Message has no media, this value is `null`. |
| `url` | string (uri) |  | The absolute URL of the Message resource. |

## chat.v2.service.role

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Role resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Role resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the Role resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `type` | `role_enum_role_type` |  |  |
| `permissions` | array of string |  | An array of the permissions the role has been granted. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Role resource. |

## chat.v2.service.user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the User resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the User resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the User resource is associated with. |
| `attributes` | string |  | The JSON string that stores application-specific data. If attributes have not been set, `{}` is returned. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `role_sid` | string |  | The SID of the [Role](https://www.twilio.com/docs/chat/rest/role-resource) assigned to the user. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). This value is often a username or an email address, and is case-sensitive. See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `is_online` | boolean |  | Whether the User is actively connected to the Service instance and online. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, if the User has never been online for the Service instance, even if the Service's `reachability_enabled` is `true`. |
| `is_notifiable` | boolean |  | Whether the User has a potentially valid Push Notification registration (APN or GCM) for the Service instance. If at least one registration exists, `true`; otherwise `false`. This value is only returned by Fetch actions that return a single resource and `null` is always returned by a Read action. This value is `null` if the Service's `reachability_enabled` is `false`, and if the User has never had a notification registration, even if the Service's `reachability_enabled` is `true`. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `joined_channels_count` | integer |  | The number of Channels the User is a Member of. |
| `links` | object (uri-map) |  | The absolute URLs of the [Channel](https://www.twilio.com/docs/chat/channels) and [Binding](https://www.twilio.com/docs/chat/rest/binding-resource) resources related to the user. |
| `url` | string (uri) |  | The absolute URL of the User resource. |

## chat.v2.service.user.user_binding

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the User Binding resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the User Binding resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the User Binding resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `endpoint` | string |  | The unique endpoint identifier for the User Binding. The format of the value depends on the `binding_type`. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's [User](https://www.twilio.com/docs/chat/rest/user-resource) within the [Service](https://www.twilio.com/docs/chat/rest/service-resource). See [access tokens](https://www.twilio.com/docs/chat/create-tokens) for more info. |
| `user_sid` | string |  | The SID of the [User](https://www.twilio.com/docs/chat/rest/user-resource) with the User Binding resource. See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `credential_sid` | string |  | The SID of the [Credential](https://www.twilio.com/docs/chat/rest/credential-resource) for the binding. See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info. |
| `binding_type` | `user_binding_enum_binding_type` |  |  |
| `message_types` | array of string |  | The [Programmable Chat message types](https://www.twilio.com/docs/chat/push-notification-configuration#push-types) the binding is subscribed to. |
| `url` | string (uri) |  | The absolute URL of the User Binding resource. |

## chat.v2.service.user.user_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the User Channel resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the User Channel resource is associated with. |
| `channel_sid` | string |  | The SID of the [Channel](https://www.twilio.com/docs/chat/channels) the User Channel resource belongs to. |
| `user_sid` | string |  | The SID of the [User](https://www.twilio.com/docs/chat/rest/user-resource) the User Channel belongs to. |
| `member_sid` | string |  | The SID of a [Member](https://www.twilio.com/docs/chat/rest/member-resource) that represents the User on the Channel. |
| `status` | `user_channel_enum_channel_status` |  |  |
| `last_consumed_message_index` | integer |  | The index of the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) in the [Channel](https://www.twilio.com/docs/chat/channels) that the Member has read. |
| `unread_messages_count` | integer |  | The number of unread Messages in the Channel for the User. Note that retrieving messages on a client endpoint does not mean that messages are consumed or read. See [Consumption Horizon feature](https://www.twilio.com/docs/chat/consumption-horizon) to learn how to mark messages as consumed. |
| `links` | object (uri-map) |  | The absolute URLs of the [Members](https://www.twilio.com/docs/chat/rest/member-resource), [Messages](https://www.twilio.com/docs/chat/rest/message-resource) , [Invites](https://www.twilio.com/docs/chat/rest/invite-resource) and, if it exists, the last [Message](https://www.twilio.com/docs/chat/rest/message-resource) for the Channel. |
| `url` | string (uri) |  | The absolute URL of the User Channel resource. |
| `notification_level` | `user_channel_enum_notification_level` |  |  |

## credential_enum_push_service

The type of push-notification service the credential is for. Can be: `gcm`, `fcm`, or `apn`.

Type: string enum: gcm, apn, fcm

## member_enum_webhook_enabled_type

Type: string enum: true, false

## message_enum_order_type

Type: string enum: asc, desc

## message_enum_webhook_enabled_type

Type: string enum: true, false

## role_enum_role_type

The type of role. Can be: `channel` for [Channel](https://www.twilio.com/docs/chat/channels) roles or `deployment` for [Service](https://www.twilio.com/docs/chat/rest/service-resource) roles.

Type: string enum: channel, deployment

## user_binding_enum_binding_type

The push technology to use for the User Binding. Can be: `apn`, `gcm`, or `fcm`.  See [push notification configuration](https://www.twilio.com/docs/chat/push-notification-configuration) for more info.

Type: string enum: gcm, apn, fcm

## user_channel_enum_channel_status

The status of the User on the Channel. Can be: `joined`, `invited`, or `notParticipating`.

Type: string enum: joined, invited, notParticipating

## user_channel_enum_notification_level

The push notification level of the User for the Channel. Can be: `default` or `muted`.

Type: string enum: default, muted

## user_channel_enum_webhook_enabled_type

Type: string enum: true, false

## user_enum_webhook_enabled_type

Type: string enum: true, false

