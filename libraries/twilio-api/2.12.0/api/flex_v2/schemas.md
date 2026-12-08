# Twilio - Flex 1.0.0 — schemas

## flex.v2.flex_user

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID of the account that created the resource. |
| `instance_sid` | string |  | The unique ID created by Twilio to identify a Flex instance. |
| `user_sid` | string |  | The unique SID identifier of the Twilio Unified User. |
| `flex_user_sid` | string |  | The unique SID identifier of the Flex User. |
| `worker_sid` | string |  | The unique SID identifier of the worker. |
| `workspace_sid` | string |  | The unique SID identifier of the workspace. |
| `flex_team_sid` | string |  | The unique SID identifier of the Flex Team. |
| `username` | string |  | Username of the User. |
| `email` | string |  | Email of the User. |
| `locale` | string |  | The locale preference of the user. |
| `roles` | array of string |  | The roles of the user. |
| `created_date` | string (date-time) |  | The date that this user was created, given in ISO 8601 format. |
| `updated_date` | string (date-time) |  | The date that this user was updated, given in ISO 8601 format. |
| `version` | integer |  | The current version of the user. |
| `url` | string (uri) |  |  |

## flex.v2.instance

| Field | Type | Required | Description |
|---|---|---|---|
| `flex_instance_sid` | string |  |  |
| `account_sid` | string |  |  |
| `status` | string enum: unknown, creation-in-progress, ready, creation-failed, deletion-in-progress, deleted, deletion-failed |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |

## flex.v2.web_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `conversation_sid` | string |  | The unique string representing the [Conversation resource](https://www.twilio.com/docs/conversations/api/conversation-resource) created. |
| `identity` | string |  | The unique string representing the User created and should be authorized to participate in the Conversation. For more details, see [User Identity & Access Tokens](https://www.twilio.com/docs/conversations/identity). |

