# Twilio - Frontline 1.0.0 — schemas

## frontline.v1.user

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the User resource. |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User. This value is often a username or an email address, and is case-sensitive. |
| `friendly_name` | string |  | The string that you assigned to describe the User. |
| `avatar` | string |  | The avatar URL which will be shown in Frontline application. |
| `state` | `user_enum_state_type` |  |  |
| `is_available` | boolean |  | Whether the User is available for new conversations. Defaults to `false` for new users. |
| `url` | string (uri) |  | An absolute API resource URL for this user. |

## user_enum_state_type

Current state of this user. Can be either `active` or `deactivated` and defaults to `active`

Type: string enum: active, deactivated

