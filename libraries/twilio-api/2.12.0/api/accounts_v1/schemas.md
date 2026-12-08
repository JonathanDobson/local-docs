# Twilio - Accounts 1.0.0 — schemas

## AccountPermission

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string |  |  |
| `permissionSid` | string |  |  |
| `type` | string |  |  |

## AccountPermissions

Type: array of `AccountPermission`

## ConfigureAccountPermissionsBody

Type: array of `PermissionWithSidOnly`

## Permission

| Field | Type | Required | Description |
|---|---|---|---|
| `continents` | number | yes |  |
| `name` | string | yes |  |
| `permissionSid` | string | yes |  |
| `prefix` | string | yes |  |

## PermissionWithSidOnly

| Field | Type | Required | Description |
|---|---|---|---|
| `permissionSid` | string | yes |  |

## Permissions

Type: array of `Permission`

## accounts.v1.auth_token_promotion

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the secondary Auth Token was created for. |
| `auth_token` | string |  | The promoted Auth Token that must be used to authenticate future API requests. |
| `date_created` | string (date-time) |  | The date and time in UTC when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The URI for this resource, relative to `https://accounts.twilio.com` |

## accounts.v1.bulk_consents

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | object |  | A list of objects where each object represents the result of processing a `correlation_id`. Each object contains the following fields: `correlation_id`, a unique 32-character UUID that maps the response to the original request; `error_code`, an integer where 0 indicates success and any non-zero value represents an error; and `error_messages`, an array of strings describing specific validation errors encountered. If the request is successful, the error_messages array will be empty. |

## accounts.v1.bulk_contacts

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | object |  | A list of objects where each object represents the result of processing a `correlation_id`. Each object contains the following fields: `correlation_id`, a unique 32-character UUID that maps the response to the original request; `error_code`, an integer where 0 indicates success and any non-zero value represents an error; and `error_messages`, an array of strings describing specific validation errors encountered. If the request is successful, the error_messages array will be empty. |

## accounts.v1.compliance_signals_check

| Field | Type | Required | Description |
|---|---|---|---|
| `signals` | object |  | The results of the requested signals. |

## accounts.v1.compliance_signals_check_problem

An error response returned by the service. It follows RFC 9457 (`application/problem+json`).

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  | A URI that identifies the error. |
| `title` | string |  | A short summary of the error. |
| `status` | integer (int32) |  | The HTTP status code. |
| `code` | integer (int32) |  | The error code returned by the service. It is the same as the HTTP status code. |
| `detail` | string |  | Details of the error, such as the failed checks. |

## accounts.v1.credential

Type: object

## accounts.v1.credential.credential_aws

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AWS resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AWS resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URI for this resource, relative to `https://accounts.twilio.com` |

## accounts.v1.credential.credential_public_key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the PublicKey resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Credential that the PublicKey resource belongs to. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URI for this resource, relative to `https://accounts.twilio.com` |

## accounts.v1.messaging_geopermissions

| Field | Type | Required | Description |
|---|---|---|---|
| `permissions` | object |  | A list of objects where each object represents the result of processing a messaging Geo Permission. Each object contains the following fields: `country_code`, the country code of the country for which the permission was updated; `type`, the type of the permission i.e. country; `enabled`, true if the permission is enabled else false; `error_code`, an integer where 0 indicates success and any non-zero value represents an error; and `error_messages`, an array of strings describing specific validation errors encountered. If the request is successful, the error_messages array will be empty. |

## accounts.v1.messaging_sms_pumping_protection

| Field | Type | Required | Description |
|---|---|---|---|
| `protection_mode` | string |  | Protection mode for SMS pumping protection (sms-pumping-protection or disabled). |
| `default_protection_level` | string |  | Required when protection_mode is "sms-pumping-protection". Default SMS pumping protection level. Options: low, medium, high. Must be omitted when protection_mode is "disabled". |
| `message_intent` | string |  | Required when protection_mode is "sms-pumping-protection". Message intent/purpose for SMS pumping protection. Example: otp, marketing, etc. Options: otp, notifications, fraud, security, customercare, delivery, education, events, polling, announcement, marketing, ai_classification. Must be omitted when protection_mode is "disabled". |
| `country_specific_protection_level` | object |  | Required when protection_mode is "sms-pumping-protection". Object mapping protection levels to country arrays. Must contain all four keys (low, medium, high, disabled) with their respective country arrays. Must be omitted when protection_mode is "disabled". |

## accounts.v1.safelist

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the SafeList resource. |
| `phone_number` | string |  | The phone number or phone number 1k prefix in SafeList. |

## accounts.v1.secondary_auth_token

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the secondary Auth Token was created for. |
| `date_created` | string (date-time) |  | The date and time in UTC when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in UTC when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `secondary_auth_token` | string |  | The generated secondary Auth Token that can be used to authenticate future API requests. |
| `url` | string (uri) |  | The URI for this resource, relative to `https://accounts.twilio.com` |

