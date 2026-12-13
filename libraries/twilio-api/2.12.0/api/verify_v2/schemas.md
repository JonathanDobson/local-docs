# Twilio - Verify 1.0.0 — schemas

## access_token_enum_factor_types

The Type of the Factor. Currently only `push` is supported.

Type: string enum: push

## challenge_enum_challenge_reasons

Reason for the Challenge to be in certain `status`. One of `none`, `not_needed` or `not_requested`.

Type: string enum: none, not_needed, not_requested

## challenge_enum_challenge_statuses

The Status of this Challenge. One of `pending`, `expired`, `approved` or `denied`.

Type: string enum: pending, expired, approved, denied

## challenge_enum_factor_types

The Factor Type of this Challenge. Currently `push` and `totp` are supported.

Type: string enum: push, totp, passkeys

## challenge_enum_list_orders

Type: string enum: asc, desc

## factor_enum_factor_statuses

The Status of this Factor. One of `unverified` or `verified`.

Type: string enum: unverified, verified

## factor_enum_factor_types

The Type of this Factor. Currently `push` and `totp` are supported.

Type: string enum: push, totp, passkeys

## factor_enum_notification_platforms

Type: string enum: apn, fcm, none

## factor_enum_totp_algorithms

Type: string enum: sha1, sha256, sha512

## form_enum_form_types

The Type of this Form. Currently only `form-push` is supported.

Type: string enum: form-push

## new_factor_enum_factor_statuses

The Status of this Factor. One of `unverified` or `verified`.

Type: string enum: unverified, verified

## new_factor_enum_factor_types

The Type of this Factor. Currently `push` and `totp` are supported.

Type: string enum: push, totp, passkeys

## new_factor_enum_notification_platforms

Type: string enum: apn, fcm, none

## new_factor_enum_totp_algorithms

Type: string enum: sha1, sha256, sha512

## verification_attempt_enum_attempt_status

Type: string enum: confirmed, unconfirmed, expired

## verification_attempt_enum_call_status

Type: string enum: queued, in-progress, completed, busy, failed, no-answer, ringing, canceled

## verification_attempt_enum_channels

A string specifying the communication channel used for the verification attempt.

Type: string enum: sms, call, email, whatsapp, rbm

## verification_attempt_enum_conversion_status

A string specifying the conversion status of the verification. A conversion happens when the user is able to provide the correct code. Possible values are `CONVERTED` and `UNCONVERTED`.

Type: string enum: converted, unconverted

## verification_attempt_enum_message_status

Type: string enum: queued, sending, sent, failed, delivered, undelivered, receiving, received, accepted, scheduled, read, partially_delivered

## verification_attempts_summary_enum_channels

Type: string enum: sms, call, email, whatsapp, rbm

## verification_check_enum_channel

The verification method to use. One of: [`email`](https://www.twilio.com/docs/verify/email), `sms`, `whatsapp`, `call`, or `sna`.

Type: string enum: sms, call, email, whatsapp, sna

## verification_enum_channel

The verification method used. One of: [`email`](https://www.twilio.com/docs/verify/email), `sms`, `whatsapp`, `call`, `sna`, or `rcs`.

Type: string enum: sms, call, email, whatsapp, sna

## verification_enum_risk_check

Risk_check overrides Fraud Prevention measures like Fraud Guard, Geo Permissions etc per verification attempt basis, allowing Verify to block traffic considered fraudulent if enabled or bypass active protections if disabled. Can be: `enable`(default) or `disable`. For SMS channel only.

Type: string enum: enable, disable

## verification_enum_status

The status of the verification. Can be: `pending`, `approved`, `canceled`, `max_attempts_reached`, `deleted`, `failed` or `expired`.

Type: string enum: canceled, approved

## verify.v2.form

| Field | Type | Required | Description |
|---|---|---|---|
| `form_type` | `form_enum_form_types` |  |  |
| `forms` | object |  | Object that contains the available forms for this type. This available forms are given in the standard [JSON Schema](https://json-schema.org/) format |
| `form_meta` | object |  | Additional information for the available forms for this type. E.g. The separator string used for `binding` in a Factor push. |
| `url` | string (uri) |  | The URL to access the forms for this type. |

## verify.v2.safelist

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the SafeList resource. |
| `phone_number` | string |  | The phone number in SafeList. |
| `url` | string (uri) |  | The absolute URL of the SafeList resource. |

## verify.v2.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The name that appears in the body of your verification messages. It can be up to 30 characters long and can include letters, numbers, spaces, dashes, underscores. Phone numbers, special characters or links are NOT allowed. It cannot contain more than 4 (consecutive or non-consecutive) digits. **This value should not contain PII.** |
| `code_length` | integer |  | The length of the verification code to generate. |
| `lookup_enabled` | boolean |  | Whether to perform a lookup with each verification started and return info about the phone number. |
| `psd2_enabled` | boolean |  | Whether to pass PSD2 transaction parameters when starting a verification. |
| `skip_sms_to_landlines` | boolean |  | Whether to skip sending SMS verifications to landlines. Requires `lookup_enabled`. |
| `dtmf_input_required` | boolean |  | Whether to ask the user to press a number before delivering the verify code in a phone call. |
| `tts_name` | string |  | The name of an alternative text-to-speech service to use in phone calls. Applies only to TTS languages. |
| `do_not_share_warning_enabled` | boolean |  | Whether to add a security warning at the end of an SMS verification body. Disabled by default and applies only to SMS. Example SMS body: `Your AppName verification code is: 1234. Don’t share this code with anyone; our employees will never ask for the code` |
| `custom_code_enabled` | boolean |  | Whether to allow sending verifications with a custom code instead of a randomly generated one. |
| `push` | object |  | Configurations for the Push factors (channel) created under this Service. |
| `totp` | object |  | Configurations for the TOTP factors (channel) created under this Service. |
| `default_template_sid` | string |  |  |
| `whatsapp` | object |  |  |
| `passkeys` | object |  |  |
| `verify_event_subscription_enabled` | boolean |  | Whether to allow verifications from the service to reach the stream-events sinks if configured |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## verify.v2.service.access_token

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Access Token. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Verify Service. |
| `entity_identity` | string |  | The unique external identifier for the Entity of the Service. |
| `factor_type` | `access_token_enum_factor_types` |  |  |
| `factor_friendly_name` | string |  | A human readable description of this factor, up to 64 characters. For a push factor, this can be the device's name. |
| `token` | string |  | The access token generated for enrollment, this is an encrypted json web token. |
| `url` | string (uri) |  | The URL of this resource. |
| `ttl` | integer |  | How long, in seconds, the access token is valid. Max: 5 minutes |
| `date_created` | string (date-time) |  | The date that this access token was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## verify.v2.service.entity

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Entity. |
| `identity` | string |  | The unique external identifier for the Entity of the Service. This identifier should be immutable, not PII, length between 8 and 64 characters, and generated by your external system, such as your user's UUID, GUID, or SID. It can only contain dash (-) separated alphanumeric characters. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `date_created` | string (date-time) |  | The date that this Entity was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Entity was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Entity. |

## verify.v2.service.entity.challenge

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Challenge. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `entity_sid` | string |  | The unique SID identifier of the Entity. |
| `identity` | string |  | Customer unique identity for the Entity owner of the Challenge. This identifier should be immutable, not PII, length between 8 and 64 characters, and generated by your external system, such as your user's UUID, GUID, or SID. It can only contain dash (-) separated alphanumeric characters. |
| `factor_sid` | string |  | The unique SID identifier of the Factor. |
| `date_created` | string (date-time) |  | The date that this Challenge was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Challenge was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_responded` | string (date-time) |  | The date that this Challenge was responded, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `expiration_date` | string (date-time) |  | The date-time when this Challenge expires, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. The default value is five (5) minutes after Challenge creation. The max value is sixty (60) minutes after creation. |
| `status` | `challenge_enum_challenge_statuses` |  |  |
| `responded_reason` | `challenge_enum_challenge_reasons` |  |  |
| `details` | object |  | Details provided to give context about the Challenge. Intended to be shown to the end user. |
| `hidden_details` | object |  | Details provided to give context about the Challenge. Intended to be hidden from the end user. It must be a stringified JSON with only strings values eg. `{"ip": "172.168.1.234"}` |
| `metadata` | object |  | Custom metadata associated with the challenge. This is added by the Device/SDK directly to allow for the inclusion of device information. It must be a stringified JSON with only strings values eg. `{"os": "Android"}`. Can be up to 1024 characters in length. |
| `factor_type` | `challenge_enum_factor_types` |  |  |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Challenge. |

## verify.v2.service.entity.challenge.notification

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Notification. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `entity_sid` | string |  | The unique SID identifier of the Entity. |
| `identity` | string |  | Customer unique identity for the Entity owner of the Challenge. This identifier should be immutable, not PII, length between 8 and 64 characters, and generated by your external system, such as your user's UUID, GUID, or SID. It can only contain dash (-) separated alphanumeric characters. |
| `challenge_sid` | string |  | The unique SID identifier of the Challenge. |
| `priority` | string |  | The priority of the notification. For `push` Challenges it's always `high` which sends the notification immediately, and can wake up a sleeping device. |
| `ttl` | integer |  | How long, in seconds, the notification is valid. Max: 5 minutes |
| `date_created` | string (date-time) |  | The date that this Notification was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## verify.v2.service.entity.factor

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Factor. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `entity_sid` | string |  | The unique SID identifier of the Entity. |
| `identity` | string |  | Customer unique identity for the Entity owner of the Factor. This identifier should be immutable, not PII, length between 8 and 64 characters, and generated by your external system, such as your user's UUID, GUID, or SID. It can only contain dash (-) separated alphanumeric characters. |
| `date_created` | string (date-time) |  | The date that this Factor was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Factor was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `friendly_name` | string |  | A human readable description of this resource, up to 64 characters. For a push factor, this can be the device's name. |
| `status` | `factor_enum_factor_statuses` |  |  |
| `factor_type` | `factor_enum_factor_types` |  |  |
| `config` | object |  | An object that contains configurations specific to a `factor_type`. |
| `metadata` | object |  | Custom metadata associated with the factor. This is added by the Device/SDK directly to allow for the inclusion of device information. It must be a stringified JSON with only strings values eg. `{"os": "Android"}`. Can be up to 1024 characters in length. For `passkeys` factors, it contains the `aaguid` of the authenticator once the factor is verified, and `date_last_approved` (ISO 8601) once the factor has been used to approve a challenge. |
| `url` | string (uri) |  | The URL of this resource. |

## verify.v2.service.entity.new_factor

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Factor. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `entity_sid` | string |  | The unique SID identifier of the Entity. |
| `identity` | string |  | Customer unique identity for the Entity owner of the Factor. This identifier should be immutable, not PII, length between 8 and 64 characters, and generated by your external system, such as your user's UUID, GUID, or SID. It can only contain dash (-) separated alphanumeric characters. |
| `binding` | object |  | Contains the `factor_type` specific secret and metadata. For push, this is `binding.public_key` and `binding.alg`. For totp, this is `binding.secret` and `binding.uri`. The `binding.uri` property is generated following the [google authenticator key URI format](https://github.com/google/google-authenticator/wiki/Key-Uri-Format), and `Factor.friendly_name` is used for the “accountname” value and `Service.friendly_name` or `Service.totp.issuer` is used for the `issuer` value. The Binding property is ONLY returned upon Factor creation. |
| `options` | object |  |  |
| `date_created` | string (date-time) |  | The date that this Factor was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Factor was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `friendly_name` | string |  | The friendly name of this Factor. This can be any string up to 64 characters, meant for humans to distinguish between Factors. For `factor_type` `push`, this could be a device name. For `factor_type` `totp`, this value is used as the “account name” in constructing the `binding.uri` property. At the same time, we recommend avoiding providing PII. |
| `status` | `new_factor_enum_factor_statuses` |  |  |
| `factor_type` | `new_factor_enum_factor_types` |  |  |
| `config` | object |  | An object that contains configurations specific to a `factor_type`. |
| `metadata` | object |  | Custom metadata associated with the factor. This is added by the Device/SDK directly to allow for the inclusion of device information. It must be a stringified JSON with only strings values eg. `{"os": "Android"}`. Can be up to 1024 characters in length. |
| `url` | string (uri) |  | The URL of this resource. |

## verify.v2.service.messaging_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) that the resource is associated with. |
| `country` | string |  | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country this configuration will be applied to. If this is a global configuration, Country will take the value `all`. |
| `messaging_service_sid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to be used to send SMS to the country of this configuration. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URL of this resource. |

## verify.v2.service.rate_limit

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Rate Limit. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Rate Limit resource. |
| `unique_name` | string |  | Provides a unique and addressable name to be assigned to this Rate Limit, assigned by the developer, to be optionally used in addition to SID. **This value should not contain PII.** |
| `description` | string |  | Description of this Rate Limit |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## verify.v2.service.rate_limit.bucket

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this Bucket. |
| `rate_limit_sid` | string |  | The Twilio-provided string that uniquely identifies the Rate Limit resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Rate Limit resource. |
| `max` | integer |  | Maximum number of requests permitted in during the interval. |
| `interval` | integer |  | Number of seconds that the rate limit will be enforced over. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The URL of this resource. |

## verify.v2.service.verification

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Verification resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Verification resource. |
| `to` | string |  | The phone number or [email](https://www.twilio.com/docs/verify/email) being verified. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |
| `channel` | `verification_enum_channel` |  |  |
| `status` | string |  | The status of the verification. Can be: `pending`, `approved`, `canceled`, `max_attempts_reached`, `deleted`, `failed` or `expired`. |
| `valid` | boolean |  | Use "status" instead. Legacy property indicating whether the verification was successful. |
| `lookup` | object |  | Information about the phone number being verified. |
| `amount` | string |  | The amount of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `payee` | string |  | The payee of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `send_code_attempts` | array of |  | An array of verification attempt objects containing the channel attempted and the channel-specific transaction SID. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sna` | object |  | The set of fields used for a silent network auth (`sna`) verification. Contains a single field with the URL to be invoked to verify the phone number. |
| `risk_response` | string |  | The outcome of the device risk evaluation requested with `Risk.TelemetryId`. Can be: `allow`, `block`, `unavailable` (the risk engine could not be reached in time) or `error` (the risk engine returned an error). Whether a `block` is enforced depends on the service configuration: in log only mode it is recorded and the verification proceeds; when enforced, no verification is created and create returns a 403. Omitted when no evaluation was attempted, either because `Risk.TelemetryId` was not provided or because the account is not enabled for device risk evaluation. |
| `url` | string (uri) |  | The absolute URL of the Verification resource. |

## verify.v2.service.verification_check

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the VerificationCheck resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the VerificationCheck resource. |
| `to` | string |  | The phone number or [email](https://www.twilio.com/docs/verify/email) being verified. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |
| `channel` | `verification_check_enum_channel` |  |  |
| `status` | string |  | The status of the verification. Can be: `pending`, `approved`, `canceled`, `max_attempts_reached`, `deleted`, `failed` or `expired`. |
| `valid` | boolean |  | Use "status" instead. Legacy property indicating whether the verification was successful. |
| `amount` | string |  | The amount of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `payee` | string |  | The payee of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `date_created` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the Verification Check resource was created. |
| `date_updated` | string (date-time) |  | The [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date and time in GMT when the Verification Check resource was last updated. |
| `sna_attempts_error_codes` | array of |  | List of error codes as a result of attempting a verification using the `sna` channel. The error codes are chronologically ordered, from the first attempt to the latest attempt. This will be an empty list if no errors occured or `null` if the last channel used wasn't `sna`. |

## verify.v2.service.webhook

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Webhook resource. |
| `service_sid` | string |  | The unique SID identifier of the Service. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The string that you assigned to describe the webhook. **This value should not contain PII.** |
| `event_types` | array of string |  | The array of events that this Webhook is subscribed to. Possible event types: `*, factor.deleted, factor.created, factor.verified, challenge.approved, challenge.denied` |
| `status` | `webhook_enum_status` |  |  |
| `version` | `webhook_enum_version` |  |  |
| `webhook_url` | string (uri) |  | The URL associated with this Webhook. |
| `webhook_method` | `webhook_enum_methods` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Webhook resource. |

## verify.v2.verification_attempt

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID that uniquely identifies the verification attempt resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Verification resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) used to generate the attempt. |
| `verification_sid` | string |  | The SID of the [Verification](https://www.twilio.com/docs/verify/api/verification) that generated the attempt. |
| `date_created` | string (date-time) |  | The date that this Attempt was created, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date that this Attempt was updated, given in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `conversion_status` | `verification_attempt_enum_conversion_status` |  |  |
| `channel` | `verification_attempt_enum_channels` |  |  |
| `price` | object |  | An object containing the charge for this verification attempt related to the channel costs and the currency used. The costs related to the succeeded verifications are not included. May not be immediately available. More information on pricing is available [here](https://www.twilio.com/en-us/verify/pricing). |
| `channel_data` | object |  | An object containing the channel specific information for an attempt. |
| `url` | string (uri) |  |  |

## verify.v2.verification_attempts_summary

| Field | Type | Required | Description |
|---|---|---|---|
| `total_attempts` | integer |  | Total of attempts made according to the provided filters |
| `total_converted` | integer |  | Total of attempts made that were confirmed by the end user, according to the provided filters. |
| `total_unconverted` | integer |  | Total of attempts made that were not confirmed by the end user, according to the provided filters. |
| `conversion_rate_percentage` | string |  | Percentage of the confirmed messages over the total, defined by (total_converted/total_attempts)*100. |
| `url` | string (uri) |  |  |

## verify.v2.verification_template

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies a Verification Template. |
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `friendly_name` | string |  | A descriptive string that you create to describe a Template. It can be up to 32 characters long. |
| `channels` | array of string |  | A list of channels that support the Template. Can include: sms, voice. |
| `translations` | object |  | An object that contains the different translations of the template. Every translation is identified by the language short name and contains its respective information as the approval status, text and created/modified date. |

## webhook_enum_methods

The method to be used when calling the webhook's URL.

Type: string enum: GET, POST

## webhook_enum_status

The webhook status. Default value is `enabled`. One of: `enabled` or `disabled`

Type: string enum: enabled, disabled

## webhook_enum_version

The webhook version. Default value is `v2` which includes all the latest fields. Version `v1` is legacy and may be removed in the future.

Type: string enum: v1, v2

