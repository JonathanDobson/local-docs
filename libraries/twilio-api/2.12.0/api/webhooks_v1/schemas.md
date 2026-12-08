# Twilio - Webhooks Configuration 1.0.0 — schemas

## AccountAuthTokenSignature

Signature configuration using the Twilio account auth token.

**Legacy:** This method couples signing to the master account credential. It is supported for
existing integrations but new integrations should use `SHARED_KEY` instead, which provides
security isolation and supports key rotation without touching account credentials.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: ACCOUNT_AUTH_TOKEN | yes | Indicates account auth token signing (legacy — prefer SHARED_KEY) |
| `algorithm` | string enum: HMAC_SHA1, HMAC_SHA256 | yes | Signing algorithm used to compute the request signature. Must be specified when creating a signature configuration via the v2 API; not modifiable afterward. |

## AuthProfile

Authentication resource that can be shared across various settings

Type: oneOf(`OAuth2AuthProfile`, `BasicAuthProfile`, `DigestAuthProfile`)

## AuthProfileList

| Field | Type | Required | Description |
|---|---|---|---|
| `authProfiles` | array of `AuthProfileSummary` |  |  |
| `meta` | `PaginationMeta` |  |  |

## AuthProfileRef

References an AuthProfile resource. Use source: REFERENCE when multiple Settings share the same auth profile.
The auth scheme is determined by the referenced AuthProfile resource.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string enum: REFERENCE | yes | Indicates credentials come from an AuthProfile resource |
| `authProfileId` | string | yes | AuthProfile resource ID (TypeID/TTID format) |

## AuthProfileSummary

Summary of an AuthProfile resource for list operations

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `type` | string enum: OAUTH2, BASIC, DIGEST | yes |  |
| `friendlyName` | string | yes |  |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |

## AuthSetting

Authentication configuration for Settings.
Discriminated by 'source' field:
- source: INLINE → credentials embedded in 'value' object; 'value.scheme' selects the auth type
- source: REFERENCE → references an AuthProfile resource via authProfileId

Type: oneOf(`InlineAuth`, `AuthProfileRef`)

## BasicAuthProfile

HTTP Basic authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique AuthProfile identifier (TypeID/TTID format) |
| `type` | string enum: BASIC | yes | Authentication type |
| `friendlyName` | string | yes | Human-readable name for identification |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |
| `username` | string | yes | Basic auth username |
| `password` | string |  | Basic auth password (never returned, stored securely as secret) |

## BasicCredentials

HTTP Basic auth credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: BASIC | yes |  |
| `username` | string | yes |  |
| `password` | string |  | Password (write-only, never returned) |

## ConnectionSetting

HTTP connection settings for webhook requests

| Field | Type | Required | Description |
|---|---|---|---|
| `connectTimeoutMs` | integer | yes | TCP connection timeout in milliseconds (100ms - 15s) |
| `readTimeoutMs` | integer | yes | Response read timeout in milliseconds (100ms - 15s) |
| `totalTimeoutMs` | integer |  | Total request timeout including retries (100ms - 60s). Optional. |
| `retryPolicy` | `RetryPolicy` |  |  |

## DefaultRule

Rule that matches all incoming requests not matched by other rules.
Only ONE default rule allowed per account. Evaluated only when no exact-match or prefix-match rule matches.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique Rule identifier (TypeID/TTID format) |
| `friendlyName` | string |  | Human-readable name for identification |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: DEFAULT | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |
| `createdAt` | string (date-time) |  |  |
| `updatedAt` | string (date-time) |  |  |

## DigestAuthProfile

HTTP Digest authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique AuthProfile identifier (TypeID/TTID format) |
| `type` | string enum: DIGEST | yes | Authentication type |
| `friendlyName` | string | yes | Human-readable name for identification |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |
| `username` | string | yes | Digest auth username |
| `password` | string |  | Digest auth password (never returned, stored securely as secret) |

## DigestCredentials

HTTP Digest auth credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: DIGEST | yes |  |
| `username` | string | yes |  |
| `password` | string |  | Password (write-only, never returned) |

## EdgeLocation

A physical PoP within an edge zone. Observable only; not used for configuration.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | PoP identifier in `{IATA}-{n}` format (e.g. `DUB-1`). Appears in `X-Twilio-Edge-Location` response header. Not valid for use in Settings.edgeZones. |
| `city` | string | yes | City where the PoP is located. |
| `country` | string | yes | ISO 3166-1 alpha-2 country code. |

## EdgeZone

A named geographic zone through which Twilio delivers webhooks.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Stable zone identifier. Use this value in Settings.edgeZones. |
| `friendlyName` | string | yes | Human-readable zone name. |
| `description` | string | yes | Routing guidance for this zone. |
| `edgeLocations` | array of `EdgeLocation` | yes | PoPs currently active within this zone. |

## EdgeZones

Edge zone configuration for webhook delivery. Omitting this field means all zones are
eligible and Twilio selects freely.

| Field | Type | Required | Description |
|---|---|---|---|
| `zones` | array of string | yes | Priority-ordered list of zone IDs. Twilio routes to the first available zone in order. Individual PoP identifiers (e.g. `IAD-1`) are not valid — use zone IDs only (see `GET /EdgeZones` for available values). |
| `allowZoneFallback` | boolean |  | Controls delivery when none of the configured zones have available PoPs. - `false` (default): delivery fails rather than routing through an unconfigured zone. - `true`: Twilio falls back to any available zone outside the configured list. |

## EdgeZonesList

Response body for GET /EdgeZones.

| Field | Type | Required | Description |
|---|---|---|---|
| `edgeZones` | array of `EdgeZone` | yes |  |
| `meta` | `PaginationMeta` |  |  |

## ExactMatchRule

Rule that matches an exact URL

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique Rule identifier (TypeID/TTID format) |
| `friendlyName` | string |  | Human-readable name for identification |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: EXACT_MATCH | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |
| `createdAt` | string (date-time) |  |  |
| `updatedAt` | string (date-time) |  |  |
| `value` | string | yes | Exact URL to match. Must be unique - only one rule per value allowed. Example: 'https://api.example.com/webhooks/voice/incoming' |

## InlineAuth

Inline credentials embedded in the Setting. Credentials are in the 'value' object, discriminated by 'value.scheme'.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string enum: INLINE | yes |  |
| `value` | oneOf(`OAuth2Credentials`, `BasicCredentials`, `DigestCredentials`, `NoCredentials`) | yes | Credential payload, discriminated by 'scheme'. |

## NoCredentials

Explicitly disables authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: NONE | yes |  |

## NoSignature

Explicitly indicates no request signing

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: NONE | yes | Indicates no signing |

## OAuth2AuthProfile

OAuth2 client credentials authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique AuthProfile identifier (TypeID/TTID format) |
| `type` | string enum: OAUTH2 | yes | Authentication type |
| `friendlyName` | string | yes | Human-readable name for identification |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |
| `tokenUrl` | string (uri) | yes | OAuth2 token endpoint URL |
| `clientId` | string | yes | OAuth2 client identifier |
| `clientSecret` | string |  | OAuth2 client secret (never returned, stored securely as secret) |
| `scope` | string |  | OAuth2 scope to request |
| `audience` | string |  | OAuth2 audience parameter |
| `clientCredentialsAuthMethod` | string enum: CLIENT_SECRET_POST, CLIENT_SECRET_BASIC |  | Client credentials authentication method (defaults to CLIENT_SECRET_POST) |

## OAuth2Credentials

OAuth2 client credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: OAUTH2 | yes |  |
| `tokenUrl` | string (uri) | yes | OAuth2 token endpoint URL |
| `clientId` | string | yes | OAuth2 client identifier |
| `clientSecret` | string |  | OAuth2 client secret (write-only, never returned) |
| `scope` | string |  | OAuth2 scope to request |
| `audience` | string |  | OAuth2 audience parameter |
| `clientCredentialsAuthMethod` | string enum: CLIENT_SECRET_POST, CLIENT_SECRET_BASIC |  | Client credentials authentication method (defaults to CLIENT_SECRET_POST) |

## Operation

Tracks status of async Rule operations

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique operation identifier (TypeID/TTID format) |
| `statusUrl` | string (uri) | yes | URL to poll for operation status (same as Location header in 202 response) |
| `status` | string enum: PENDING, RUNNING, COMPLETED, CANCELLED, FAILED | yes | Current state of the operation: - PENDING: Accepted, not yet started - RUNNING: Propagating to all regions (typically 30-60 seconds) - COMPLETED: Rule active globally - CANCELLED: Operation was cancelled before completion - FAILED: Operation could not complete; see error field for details |
| `error` | allOf(`OperationError`) |  | Present only when status is FAILED |
| `resourceId` | string |  | ID of the affected resource |
| `createdAt` | string (date-time) | yes |  |
| `completedAt` | string (date-time) |  |  |
| `retentionPeriod` | string (duration) | yes | ISO-8601 duration for how long this Operation record is retained after creation (fixed at 7 days) |

## OperationError

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string (uri) | yes | URI identifying the problem type |
| `title` | string | yes | Short human-readable summary of the problem type |
| `code` | integer | yes | Twilio-specific numeric error code |
| `detail` | string | yes | Human-readable explanation specific to this occurrence |

## OperationsList

| Field | Type | Required | Description |
|---|---|---|---|
| `operations` | array of `Operation` |  |  |
| `meta` | `PaginationMeta` |  |  |

## PaginationMeta

Pagination metadata containing navigation tokens and result information,
this schema should according to convention be added to the response
payload's 'meta' attribute

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes | The key of the list property contains the actual data items. This enables programmatic iteration over paginated results. |
| `pageSize` | integer | yes | The page size used for this request (the requested value, or the default/max-capped value if none was requested). The number of items actually returned in the list may be less than this on the last page. |
| `previousToken` | string |  | Token to fetch the previous page of results. Only included if there is a previous page, otherwise omitted. |
| `nextToken` | string |  | Token to fetch the next page of results. Only included if there is a next page, otherwise omitted. |

## PatchAuthProfile

Request body for PATCH AuthProfile - only friendlyName can be updated

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for identification |

## PatchDefaultRule

Switches (or keeps) the rule as the account's default rule. Only one default rule allowed per account.

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: DEFAULT | yes |  |
| `settings` | array of `SettingReference` |  | Settings to apply with traffic distribution (percentages must sum to 100) |

## PatchExactMatchRule

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: EXACT_MATCH | yes |  |
| `value` | string | yes | New exact URL to match, MUST be unique across all exact match rules and MUST NOT end with `/`. |
| `settings` | array of `SettingReference` |  | Settings to apply with traffic distribution (percentages must sum to 100) |

## PatchMetadataOnlyRule

No matchType field - leaves current match config (matchType/prefix/value) unchanged.

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `settings` | array of `SettingReference` |  | Settings to apply with traffic distribution (percentages must sum to 100) |

## PatchPrefixMatchRule

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: PREFIX_MATCH | yes |  |
| `prefix` | string | yes | New URL prefix to match, MUST be unique across all prefix match rules and MUST end with `/`. |
| `settings` | array of `SettingReference` |  | Settings to apply with traffic distribution (percentages must sum to 100) |

## PatchRule

Request body for PATCH Rule - partially updates the rule.
Omit matchType to leave match config unchanged (metadata/settings-only update).
Include matchType to change match type and value together (requires the companion field for that type).

Type: oneOf(`PatchPrefixMatchRule`, `PatchExactMatchRule`, `PatchDefaultRule`, `PatchMetadataOnlyRule`)

## PatchSetting

Request body for PATCH Setting - only friendlyName and description can be updated

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name |
| `description` | string |  | Optional description of the Setting's purpose and usage |

## PatchSharedKey

Request body for updating a SharedKey's friendlyName only

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the SharedKey |

## PostAuthProfile

Request body for creating a new AuthProfile resource

Type: oneOf(`PostOAuth2AuthProfile`, `PostBasicAuthProfile`, `PostDigestAuthProfile`)

## PostAuthSetting

Authentication configuration for creating a Setting.
Discriminated by 'source' field:
- source: INLINE → credentials embedded in 'value' object; 'value.scheme' selects the auth type
- source: REFERENCE → references an AuthProfile resource via authProfileId

Type: oneOf(`PostInlineAuth`, `AuthProfileRef`)

## PostBasicAuthProfile

HTTP Basic authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: BASIC | yes | Authentication type |
| `friendlyName` | string |  | Human-readable name for identification (optional, defaults to blank) |
| `username` | string | yes | Basic auth username |
| `password` | string | yes | Basic auth password (never returned, stored securely as secret) |

## PostBasicCredentials

HTTP Basic auth credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: BASIC | yes |  |
| `username` | string | yes |  |
| `password` | string | yes | Password (write-only, never returned) |

## PostDefaultRule

Default rule - matches all incoming requests, no additional fields required, there can only be one default rule per account.

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule (optional, defaults to blank) |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: DEFAULT | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |

## PostDigestAuthProfile

HTTP Digest authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: DIGEST | yes | Authentication type |
| `friendlyName` | string |  | Human-readable name for identification (optional, defaults to blank) |
| `username` | string | yes | Digest auth username |
| `password` | string | yes | Digest auth password (never returned, stored securely as secret) |

## PostDigestCredentials

HTTP Digest auth credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: DIGEST | yes |  |
| `username` | string | yes |  |
| `password` | string | yes | Password (write-only, never returned) |

## PostExactMatchRule

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule (optional, defaults to blank) |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: EXACT_MATCH | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |
| `value` | string | yes | Exact URL to match, MUST be unique across all exact match rules and MUST NOT end with `/`. |

## PostInlineAuth

Inline credentials embedded in the Setting. Credentials are in the 'value' object, discriminated by 'value.scheme'.

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string enum: INLINE | yes |  |
| `value` | oneOf(`PostOAuth2Credentials`, `PostBasicCredentials`, `PostDigestCredentials`, `NoCredentials`) | yes | Credential payload, discriminated by 'scheme'. |

## PostOAuth2AuthProfile

OAuth2 client credentials authentication

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: OAUTH2 | yes | Authentication type |
| `friendlyName` | string |  | Human-readable name for identification (optional, defaults to blank) |
| `tokenUrl` | string (uri) | yes | OAuth2 token endpoint URL |
| `clientId` | string | yes | OAuth2 client identifier |
| `clientSecret` | string | yes | OAuth2 client secret (never returned, stored securely as secret) |
| `scope` | string |  | OAuth2 scope to request |
| `audience` | string |  | OAuth2 audience parameter |
| `clientCredentialsAuthMethod` | string enum: CLIENT_SECRET_POST, CLIENT_SECRET_BASIC |  | Client credentials authentication method (defaults to CLIENT_SECRET_POST) |

## PostOAuth2Credentials

OAuth2 client credentials

| Field | Type | Required | Description |
|---|---|---|---|
| `scheme` | string enum: OAUTH2 | yes |  |
| `tokenUrl` | string (uri) | yes | OAuth2 token endpoint URL |
| `clientId` | string | yes | OAuth2 client identifier |
| `clientSecret` | string | yes | OAuth2 client secret (write-only, never returned) |
| `scope` | string |  | OAuth2 scope to request |
| `audience` | string |  | OAuth2 audience parameter |
| `clientCredentialsAuthMethod` | string enum: CLIENT_SECRET_POST, CLIENT_SECRET_BASIC |  | Client credentials authentication method (defaults to CLIENT_SECRET_POST) |

## PostPrefixMatchRule

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the Rule (optional, defaults to blank) |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: PREFIX_MATCH | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |
| `prefix` | string | yes | URL prefix to match, MUST be unique across all prefix match rules and MUST end with `/`. |

## PostRule

Request body for creating a new Rule.
Uses discriminator on matchType - each type has different required fields.

Type: oneOf(`PostPrefixMatchRule`, `PostExactMatchRule`, `PostDefaultRule`)

## PostSetting

Request body for creating a new Setting

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name (optional, defaults to blank) |
| `description` | string |  | Optional description of the Setting's purpose and usage |
| `auth` | `PostAuthSetting` | yes |  |
| `signature` | `SignatureSetting` |  |  |
| `connection` | allOf(`ConnectionSetting`) |  | HTTP connection settings. If omitted, system defaults are applied. |
| `edgeZones` | allOf(`EdgeZones`) |  | Edge zone configuration for webhook delivery. When omitted, all zones are eligible and Twilio selects freely. When set, `zones` lists preferred zones in priority order. |

## PostSharedKey

Request body for creating a new SharedKey

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Human-readable name for the signing key (optional, defaults to blank) |

## PrefixMatchRule

Rule that matches URLs starting with a prefix

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique Rule identifier (TypeID/TTID format) |
| `friendlyName` | string |  | Human-readable name for identification |
| `description` | string |  | Optional description of the Rule's purpose and usage |
| `matchType` | string enum: PREFIX_MATCH | yes |  |
| `settings` | array of `SettingReference` | yes | Settings to apply with traffic distribution (percentages must sum to 100) |
| `createdAt` | string (date-time) |  |  |
| `updatedAt` | string (date-time) |  |  |
| `prefix` | string | yes | URL prefix to match. Must be unique - only one rule per prefix allowed. Example: 'https://api.example.com/webhooks/' |

## RetryPolicy

Retry behavior for failed webhook requests.
If not specified, no retries are attempted (retryCount: 0 is the default).

| Field | Type | Required | Description |
|---|---|---|---|
| `retryCount` | integer | yes | Number of retry attempts (default: 0, no retries) |
| `retryOn` | array of string enum: HTTP_4XX, HTTP_5XX, CONNECTION_TIMEOUT, READ_TIMEOUT, ALL | yes | Conditions that trigger retries: - HTTP_4XX: Retry on 4xx HTTP status codes - HTTP_5XX: Retry on 5xx HTTP status codes - CONNECTION_TIMEOUT: Retry on TCP/TLS connection failures - READ_TIMEOUT: Retry when server doesn't respond in time - ALL: Retry on all failure types |

## Rule

URL matching rule that applies Settings to webhook requests.
Rules are discriminated by matchType - each type has different required fields.

Type: oneOf(`PrefixMatchRule`, `ExactMatchRule`, `DefaultRule`)

## RuleOperationResponse

Response body for async Rule operations (202 Accepted).
Contains the Operation tracking object and, for create/update, the Rule state.
For delete operations, `rule` is omitted since the resource is being removed.

| Field | Type | Required | Description |
|---|---|---|---|
| `operation` | allOf(`Operation`) | yes | Operation tracking object — poll statusUrl for completion |
| `rule` | allOf(`Rule`) |  | State of the Rule resource at the time the operation was accepted (omitted for DELETE) |

## RulesList

| Field | Type | Required | Description |
|---|---|---|---|
| `rules` | array of `Rule` |  |  |
| `meta` | `PaginationMeta` |  |  |

## Setting

Reusable webhook configuration combining auth, signing, and connection settings

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique Setting identifier (TypeID/TTID format) |
| `type` | string enum: SYSTEM, CUSTOMER | yes | Setting ownership (read-only): - **system**: Managed by Twilio - Twilio provides managed Settings to simplify your onboarding journey - Cannot be modified or deleted - Used for default account configuration - **customer**: Created by you - Can update friendlyName via PATCH - Can delete via DELETE (if not in use) - Core config (auth, signature) is immutable |
| `friendlyName` | string | yes | Human-readable name |
| `description` | string |  | Optional description of the Setting's purpose and usage |
| `auth` | `AuthSetting` |  |  |
| `signature` | `SignatureSetting` |  |  |
| `connection` | allOf(`ConnectionSetting`) |  | HTTP connection settings. If omitted, system defaults are applied. |
| `edgeZones` | allOf(`EdgeZones`) |  | Edge zone configuration for webhook delivery. When omitted, all zones are eligible and Twilio selects freely. When set, `zones` lists preferred zones in priority order. |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |

## SettingReference

Reference to a Setting with traffic percentage

| Field | Type | Required | Description |
|---|---|---|---|
| `settingId` | string | yes | Setting resource ID (TypeID format) |
| `percentage` | integer | yes | Percentage of traffic to route (all settings in rule must sum to 100) |

## SettingsList

| Field | Type | Required | Description |
|---|---|---|---|
| `settings` | array of `Setting` |  |  |
| `meta` | `PaginationMeta` |  |  |

## SharedKey

Webhook signing key for request signature validation

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique SharedKey identifier (TypeID/TTID format) |
| `friendlyName` | string | yes | Human-readable name for identification |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |

## SharedKeySignature

Signature configuration using a SharedKey.
The sharedKeyId references a SharedKey resource for signing webhook requests.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: SHARED_KEY | yes | Indicates SharedKey-based signing |
| `sharedKeyId` | string | yes | SharedKey SID to use for signing |
| `algorithm` | string enum: HMAC_SHA1, HMAC_SHA256 | yes | Signing algorithm used to compute the request signature. Must be specified when creating a signature configuration via the v2 API; not modifiable afterward. |

## SharedKeySummary

Summary of a SharedKey for list operations (secret never included)

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `friendlyName` | string | yes |  |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |

## SharedKeyWithSecret

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique SharedKey identifier (TypeID/TTID format) |
| `friendlyName` | string | yes | Human-readable name for identification |
| `createdAt` | string (date-time) | yes |  |
| `updatedAt` | string (date-time) | yes |  |
| `secret` | string | yes | Signing secret (only returned on POST, cannot be retrieved later) |

## SharedKeysList

| Field | Type | Required | Description |
|---|---|---|---|
| `sharedKeys` | array of `SharedKeySummary` |  |  |
| `meta` | `PaginationMeta` |  |  |

## SignatureSetting

Webhook request signing configuration.
Uses discriminator on 'type' field to determine required properties.
Use type: none to explicitly disable signing.

Type: oneOf(`SharedKeySignature`, `AccountAuthTokenSignature`, `NoSignature`)

## TestDeliveryResult

Delivery outcome of a webhook test

| Field | Type | Required | Description |
|---|---|---|---|
| `outcome` | string enum: DELIVERED, FAILED | yes | Whether the webhook was successfully delivered to the target endpoint |
| `response` | object | yes | HTTP response received from target endpoint with the result of the webhook call. |
| `timing` | object | yes | Delivery timing information |
| `error` | string |  | Human-readable error message (present only when outcome is FAILED) |

## TestRequest

Request to test webhook delivery

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) | yes | Target webhook URL to test |
| `settingId` | string | yes | Setting to use for test configuration |
| `method` | string enum: GET, POST |  | HTTP method to use when sending the test webhook request |

## TestResult

Result of a webhook test

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) | yes |  |
| `result` | `TestDeliveryResult` | yes |  |
| `createdAt` | string (date-time) | yes |  |

## TwilioServiceErrorResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string (uri) | yes |  |
| `title` | string | yes |  |
| `status` | integer | yes |  |
| `detail` | string | yes |  |
| `code` | integer | yes |  |

