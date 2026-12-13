# Organization Public API 1.0.0 — schemas

## JsonPatch

| Field | Type | Required | Description |
|---|---|---|---|
| `op` | string enum: add, remove, replace |  |  |
| `path` | string |  |  |
| `value` | string |  |  |

## PublicApiAccountResponse

Page content

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string (AccountSid) |  | Twilio account sid |
| `friendly_name` | string |  | Account friendly name |
| `status` | string enum: active, suspended, pending_closure, closed |  | Account status |
| `owner_sid` | string (UserSid) |  | Twilio account sid |
| `date_created` | string (date-time) |  | The date and time when the account was created in the system |

## PublicApiAccountResponsePage

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `PublicApiAccountResponse` |  | Page content |
| `meta` | object |  |  |

## PublicApiCreateAccountRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string | yes | Account friendly name |
| `ownerSid` | string (UserSid) |  | Optional owner sid. If not provided, the owner will be the organization owner. |

## PublicApiCreateAccountResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string (AccountSid) |  | Twilio account sid for the new account, creation is asynchronous owner. |

## PublicApiCreateRoleAssignmentRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `role_sid` | string (IamRoleSid) | yes | Twilio Role Sid representing assigned role |
| `scope` | string (Sid) | yes | Twilio Sid representing scope of this assignment |
| `identity` | string (Sid) | yes | Twilio Sid representing identity of this assignment |
| `resource_type` | string |  | The resource type for resource-level role assignments |
| `resource_id` | string |  | The resource id for resource-level role assignments |

## PublicApiCreateRoleAssignmentResponsePage

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `PublicApiRoleAssignmentResponse` |  | Page content |
| `meta` | object |  |  |

## PublicApiRoleAssignmentResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (IamRoleAssignmentSid) |  | Twilio Role Assignment Sid representing this role assignment |
| `role_sid` | string (IamRoleSid) |  | Twilio Role Sid representing assigned role |
| `scope` | string (Sid) |  | Twilio Sid representing identity of this assignment |
| `identity` | string (Sid) |  | Twilio Sid representing scope of this assignment |
| `resource_type` | string |  | The resource type for resource-level role assignments |
| `resource_id` | string |  | The resource id for resource-level role assignments |

## ScimEmailAddress

Email address list of the user. Primary email must be defined if there are more than 1 email. Primary email must match the username.

| Field | Type | Required | Description |
|---|---|---|---|
| `primary` | boolean |  | Indicates if this email address is the primary one |
| `value` | string |  | The actual email address value |
| `type` | string |  | The type of email address (e.g., work, home, etc.) |

## ScimError

| Field | Type | Required | Description |
|---|---|---|---|
| `schemas` | array of string |  | Schema URIs that define the contents of the error structure |
| `detail` | string |  | A human-readable description of the error |
| `scimType` | string enum: invalidFilter, uniqueness, mutability, invalidValue, invalidSyntax |  | A scimType error code as defined in RFC7644 |
| `status` | string |  | Http status code |
| `code` | integer (int32) |  | Twilio-specific error code |
| `moreInfo` | string |  | Link to Error Code References |

## ScimMeta

Meta

| Field | Type | Required | Description |
|---|---|---|---|
| `resourceType` | string |  | Indicates the type of the resource |
| `created` | string (date-time) |  | The date and time when the resource was created in the system |
| `lastModified` | string (date-time) |  | The date and time when the resource was last modified |
| `version` | string |  | A version identifier for the resource. This can be used to manage resource versioning and concurrency control. |

## ScimName

User's name

| Field | Type | Required | Description |
|---|---|---|---|
| `givenName` | string |  | The user's first or given name |
| `familyName` | string |  | The user's last or family name |

## ScimPatchOperation

| Field | Type | Required | Description |
|---|---|---|---|
| `op` | string |  | The operation to perform |
| `path` | string |  |  |
| `value` | object |  |  |

## ScimPatchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `schemas` | array of string |  |  |
| `Operations` | array of `ScimPatchOperation` |  |  |

## ScimResourceTypes

| Field | Type | Required | Description |
|---|---|---|---|
| `Resources` | array of object |  |  |

## ScimUser

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Unique Twilio user sid |
| `externalId` | string |  | External unique resource id defined by provisioning client |
| `userName` | string | yes | Unique username, MUST be same as primary email address |
| `displayName` | string |  | User friendly display name |
| `name` | `ScimName` |  |  |
| `emails` | array of `ScimEmailAddress` |  | Email address list of the user. Primary email must be defined if there are more than 1 email. Primary email must match the username. |
| `active` | boolean |  | Indicates whether the user is active |
| `locale` | string |  | User's locale |
| `timezone` | string |  | User's time zone |
| `schemas` | array of string |  | An array of URIs that indicate the schemas supported for this user resource |
| `meta` | `ScimMeta` |  |  |

## ScimUserPage

| Field | Type | Required | Description |
|---|---|---|---|
| `Resources` | array of `ScimUser` |  |  |
| `totalResults` | integer (int32) |  |  |
| `schemas` | array of string |  |  |

## TwilioServiceErrorResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | integer (int32) |  | Twilio-specific error code |
| `message` | string |  | Error message |
| `moreInfo` | string |  | Link to Error Code References |
| `status` | integer (int32) |  | HTTP response status code |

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

