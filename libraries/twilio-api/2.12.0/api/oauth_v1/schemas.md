# Twilio - Oauth 1.0.0 — schemas

## oauth.v1.authorize

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  | The callback URL |

## oauth.v1.token

| Field | Type | Required | Description |
|---|---|---|---|
| `access_token` | string |  | Token which carries the necessary information to access a Twilio resource directly. |
| `refresh_token` | string |  | Token which carries the information necessary to get a new access token. |
| `id_token` | string |  | Token which carries the information necessary of user profile. |
| `token_type` | string |  | Token type |
| `expires_in` | integer (int64) |  |  |

