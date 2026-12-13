# Twilio - Ip_messaging 1.0.0 — schemas

## binding_enum_binding_type

Type: string enum: gcm, apn, fcm

## channel_enum_channel_type

Type: string enum: public, private

## channel_enum_webhook_enabled_type

Type: string enum: true, false

## channel_webhook_enum_method

Type: string enum: GET, POST

## channel_webhook_enum_type

Type: string enum: webhook, trigger, studio

## credential_enum_push_service

Type: string enum: gcm, apn, fcm

## ip_messaging.v2.credential

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `type` | `credential_enum_push_service` |  |  |
| `sandbox` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `default_service_role_sid` | string |  |  |
| `default_channel_role_sid` | string |  |  |
| `default_channel_creator_role_sid` | string |  |  |
| `read_status_enabled` | boolean |  |  |
| `reachability_enabled` | boolean |  |  |
| `typing_indicator_timeout` | integer |  |  |
| `consumption_report_interval` | integer |  |  |
| `limits` | object |  |  |
| `pre_webhook_url` | string |  |  |
| `post_webhook_url` | string |  |  |
| `webhook_method` | string |  |  |
| `webhook_filters` | array of string |  |  |
| `pre_webhook_retry_count` | integer |  |  |
| `post_webhook_retry_count` | integer |  |  |
| `notifications` | object |  |  |
| `media` | object |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## ip_messaging.v2.service.binding

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `endpoint` | string |  |  |
| `identity` | string |  |  |
| `credential_sid` | string |  |  |
| `binding_type` | `binding_enum_binding_type` |  |  |
| `message_types` | array of string |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## ip_messaging.v2.service.channel

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `unique_name` | string |  |  |
| `attributes` | string |  |  |
| `type` | `channel_enum_channel_type` |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `created_by` | string |  |  |
| `members_count` | integer |  |  |
| `messages_count` | integer |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## ip_messaging.v2.service.channel.channel_webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `channel_sid` | string |  |  |
| `type` | string |  |  |
| `url` | string (uri) |  |  |
| `configuration` | object |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |

## ip_messaging.v2.service.channel.invite

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `channel_sid` | string |  |  |
| `service_sid` | string |  |  |
| `identity` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `role_sid` | string |  |  |
| `created_by` | string |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service.channel.member

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `channel_sid` | string |  |  |
| `service_sid` | string |  |  |
| `identity` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `role_sid` | string |  |  |
| `last_consumed_message_index` | integer |  |  |
| `last_consumption_timestamp` | string (date-time) |  |  |
| `url` | string (uri) |  |  |
| `attributes` | string |  |  |

## ip_messaging.v2.service.channel.message

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `attributes` | string |  |  |
| `service_sid` | string |  |  |
| `to` | string |  |  |
| `channel_sid` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `last_updated_by` | string |  |  |
| `was_edited` | boolean |  |  |
| `from` | string |  |  |
| `body` | string |  |  |
| `index` | integer |  |  |
| `type` | string |  |  |
| `media` | object |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service.role

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `type` | `role_enum_role_type` |  |  |
| `permissions` | array of string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service.user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `attributes` | string |  |  |
| `friendly_name` | string |  |  |
| `role_sid` | string |  |  |
| `identity` | string |  |  |
| `is_online` | boolean |  |  |
| `is_notifiable` | boolean |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `joined_channels_count` | integer |  |  |
| `links` | object (uri-map) |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service.user.user_binding

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `endpoint` | string |  |  |
| `identity` | string |  |  |
| `user_sid` | string |  |  |
| `credential_sid` | string |  |  |
| `binding_type` | `user_binding_enum_binding_type` |  |  |
| `message_types` | array of string |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v2.service.user.user_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `channel_sid` | string |  |  |
| `user_sid` | string |  |  |
| `member_sid` | string |  |  |
| `status` | `user_channel_enum_channel_status` |  |  |
| `last_consumed_message_index` | integer |  |  |
| `unread_messages_count` | integer |  |  |
| `links` | object (uri-map) |  |  |
| `url` | string (uri) |  |  |
| `notification_level` | `user_channel_enum_notification_level` |  |  |

## member_enum_webhook_enabled_type

Type: string enum: true, false

## message_enum_order_type

Type: string enum: asc, desc

## message_enum_webhook_enabled_type

Type: string enum: true, false

## role_enum_role_type

Type: string enum: channel, deployment

## user_binding_enum_binding_type

Type: string enum: gcm, apn, fcm

## user_channel_enum_channel_status

Type: string enum: joined, invited, not_participating

## user_channel_enum_notification_level

Type: string enum: default, muted

## user_enum_webhook_enabled_type

Type: string enum: true, false

