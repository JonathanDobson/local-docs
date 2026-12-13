# User OAuth API 1.0.0 — schemas

## Auth0AuthenticationCodeExchangeRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `authorizationCode` | string | yes |  |
| `state` | string |  |  |
| `codeVerifier` | string |  |  |
| `nonce` | string |  |  |

## Auth0AuthorizeResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string |  |  |
| `redirect` | string | yes |  |
| `isSso` | boolean |  |  |

## Auth0LoginEmailRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string | yes |  |
| `callbackUri` | string |  |  |
| `returnTo` | string |  |  |
| `g` | string |  |  |
| `t` | string |  |  |

## Auth0RefreshScopedTokenRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string |  | The SID of the account to be authorized for the user. |
| `organizationSid` | string (OrganizationSid) |  |  |
| `authorizationContext` | string enum: account, user, organization |  |  |
| `active` | boolean |  | Whether this request represents user activity (true) or polling (false) |

## Auth0RefreshTokenHeartbeatResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `isValid` | boolean | yes | True if session is valid, false if expired or invalid |
| `expiresAt` | string (date-time) |  | datetime string when the session expires, only present if isValid is true |
| `lastActiveAt` | string (date-time) |  | datetime string when the session was refreshed, only present if isValid is true |

## Auth0RefreshTokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `accessToken` | string | yes |  |

## Auth0SignupRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string | yes |  |
| `deeplink` | string |  |  |
| `organizationSid` | string (OrganizationSid) |  |  |
| `notificationSid` | string (IdentityNotificationSid) |  |  |
| `oneConsole` | boolean |  |  |

## Auth0TestLoginRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string | yes |  |
| `password` | string | yes |  |

## Auth0TestLoginResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `accessToken` | string | yes |  |
| `idToken` | string |  |  |

## Auth0TokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `accessToken` | string | yes |  |
| `idToken` | string | yes |  |
| `authContext` | string | yes |  |
| `isPurgatory` | boolean | yes |  |
| `returnTo` | string (uri) |  | The post-signup redirect URL from the signed state, present only when it matched the 1Console return allowlist. |

## Error

Generic error

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  | Twilio-specific error code |
| `message` | string |  | Error message |
| `more_info` | string |  | Link to Error Code References |
| `status` | integer (int32) |  | HTTP response status code |

## ErrorThrottled

Generic error

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  | Twilio-specific error code |
| `message` | string |  | Error message |
| `more_info` | string |  | Link to Error Code References |
| `status` | integer (int32) |  | HTTP response status code |
| `throttled_until` | string (date-time) |  | how long request is throttled for |

## SessionMetadataResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `isHipaaUser` | boolean | yes |  |
| `sessionIdleTimeout` | integer | yes |  |
| `isVerificationRequired` | boolean | yes |  |
| `authProvider` | string |  | Identity provider that authenticated this session: auth0 or whitney. |

## V2Oauth2ServiceTokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `access_token` | string |  | Token which carries the necessary information to access a Twilio resource directly. |
| `token_type` | string |  | Token type |
| `expires_in` | integer (int64) |  |  |

## V2Oauth2TokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `access_token` | string |  | Token which carries the necessary information to access a Twilio resource directly. |
| `refresh_token` | string |  | Token which carries the information necessary to get a new access token. |
| `id_token` | string |  | Token which carries the information necessary of user profile. |
| `token_type` | string |  | Token type |
| `expires_in` | integer (int64) |  |  |

## V2OauthAuth0CallbackResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  | The redirect URL |

## oauth.v2.authorize

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  | The callback URL |

