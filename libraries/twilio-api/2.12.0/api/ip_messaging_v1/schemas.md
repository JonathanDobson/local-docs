# Twilio - Ip_messaging 1.0.0 — schemas

## channel_enum_channel_type

Type: string enum: public, private

## credential_enum_push_service

Type: string enum: gcm, apn, fcm

## ip_messaging.v1.credential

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

## ip_messaging.v1.service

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
| `webhooks` | object |  |  |
| `pre_webhook_url` | string |  |  |
| `post_webhook_url` | string |  |  |
| `webhook_method` | string |  |  |
| `webhook_filters` | array of string |  |  |
| `notifications` | object |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## ip_messaging.v1.service.channel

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

## ip_messaging.v1.service.channel.invite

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

## ip_messaging.v1.service.channel.member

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

## ip_messaging.v1.service.channel.message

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
| `was_edited` | boolean |  |  |
| `from` | string |  |  |
| `body` | string |  |  |
| `index` | integer |  |  |
| `url` | string (uri) |  |  |

## ip_messaging.v1.service.role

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

## ip_messaging.v1.service.user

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

## ip_messaging.v1.service.user.user_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  |  |
| `service_sid` | string |  |  |
| `channel_sid` | string |  |  |
| `member_sid` | string |  |  |
| `status` | `user_channel_enum_channel_status` |  |  |
| `last_consumed_message_index` | integer |  |  |
| `unread_messages_count` | integer |  |  |
| `links` | object (uri-map) |  |  |

## message_enum_order_type

Type: string enum: asc, desc

## role_enum_role_type

Type: string enum: channel, deployment

## user_channel_enum_channel_status

Type: string enum: joined, invited, not_participating

