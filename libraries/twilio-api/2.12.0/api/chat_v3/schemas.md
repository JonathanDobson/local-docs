# Twilio - Chat 1.0.0 — schemas

## channel_enum_channel_type

The visibility of the channel. Can be: `public` or `private`.

Type: string enum: public, private

## channel_enum_webhook_enabled_type

Type: string enum: true, false

## chat.v3.channel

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
| `messaging_service_sid` | string |  | The unique ID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) this channel belongs to. |
| `url` | string (uri) |  | The absolute URL of the Channel resource. |

