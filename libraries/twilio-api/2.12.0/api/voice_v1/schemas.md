# Twilio - Voice 1.0.0 — schemas

## AddPhoneNumber

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number_sid` | `ConnectorPhoneNumberSid` |  |  |
| `e164` | `ConnectorE164` |  |  |

## ConnectorAccountSid

Type: string

## ConnectorApplicationSid

Type: string

## ConnectorDto

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | `ConnectorId` | yes |  |
| `type` | `ConnectorType` | yes |  |
| `friendly_name` | `ConnectorFriendlyName` | yes |  |
| `account_sid` | `ConnectorAccountSid` | yes |  |
| `external_id` | `ConnectorExternalId` | yes |  |
| `external_consent_id` | `ConnectorExternalConsentId` | yes |  |
| `date_created` | string | yes |  |
| `date_updated` | string | yes |  |
| `state` | `ConnectorState` | yes |  |

## ConnectorE164

Type: string

## ConnectorExternalConsentId

Type: string

## ConnectorExternalId

Type: string

## ConnectorFriendlyName

Type: string

## ConnectorId

Type: string

## ConnectorPage

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of `ConnectorDto` | yes |  |
| `meta` | object | yes |  |

## ConnectorPageMeta

| Field | Type | Required | Description |
|---|---|---|---|
| `previous_token` | string |  |  |
| `next_token` | string |  |  |

## ConnectorPhoneNumberSid

Type: string

## ConnectorState

Type: string enum: INIT, PROVISIONING, READY, FAILED

## ConnectorType

Type: string enum: teams

## CreateConnector

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `ConnectorType` | yes |  |
| `friendly_name` | `ConnectorFriendlyName` | yes |  |
| `external_id` | `ConnectorExternalId` | yes |  |
| `external_consent_id` | `ConnectorExternalConsentId` | yes |  |

## CreateNumberConfig

| Field | Type | Required | Description |
|---|---|---|---|
| `application_sid` | `ConnectorApplicationSid` | yes |  |

## GetPhoneNumber

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number_sid` | `ConnectorPhoneNumberSid` |  |  |
| `e164` | `ConnectorE164` |  |  |
| `state` | `PhoneNumberState` |  |  |

## PhoneNumberPage

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of `GetPhoneNumber` | yes |  |
| `meta` | object | yes |  |

## PhoneNumberState

Type: string enum: INIT, UPLOADING, READY, RELEASING, RELEASED, ORDER_FAILED, FAILED

## UpdateConnector

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | `ConnectorType` |  |  |
| `friendly_name` | `ConnectorFriendlyName` |  |  |
| `external_id` | `ConnectorExternalId` |  |  |
| `external_consent_id` | `ConnectorExternalConsentId` |  |  |

## recording_enum_source

Type: string enum: DialVerb, Conference, OutboundAPI, Trunking, RecordVerb, StartCallRecordingAPI, StartConferenceRecordingAPI

## recording_enum_status

Type: string enum: in-progress, paused, stopped, processing, completed, absent

## voice.v1.archived_call

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | string (date) |  | The date |
| `sid` | string |  | The call sid |
| `url` | string (uri) |  | The absolute URL of the resource. |

## voice.v1.byoc_trunk

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the BYOC Trunk resource. |
| `sid` | string |  | The unique string that that we created to identify the BYOC Trunk resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `voice_url` | string (uri) |  | The URL we call using the `voice_method` when the BYOC Trunk receives a call. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML requested from `voice_url`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `status_callback_url` | string (uri) |  | The URL that we call to pass status parameters (such as call ended) to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback_url`. Either `GET` or `POST`. |
| `cnam_lookup_enabled` | boolean |  | Whether Caller ID Name (CNAM) lookup is enabled for the trunk. If enabled, all inbound calls to the BYOC Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `connection_policy_sid` | string |  | The SID of the Connection Policy that Twilio will use when routing traffic to your communications infrastructure. |
| `from_domain_sid` | string |  | The SID of the SIP Domain that should be used in the `From` header of originating calls sent to your SIP infrastructure. If your SIP infrastructure allows users to "call back" an incoming call, configure this with a [SIP Domain](https://www.twilio.com/docs/voice/api/sending-sip) to ensure proper routing. If not configured, the from domain will default to "sip.twilio.com". |
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## voice.v1.connection_policy

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Connection Policy resource. |
| `sid` | string |  | The unique string that we created to identify the Connection Policy resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## voice.v1.connection_policy.connection_policy_target

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Target resource. |
| `connection_policy_sid` | string |  | The SID of the Connection Policy that owns the Target. |
| `sid` | string |  | The unique string that we created to identify the Target resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `target` | string (uri) |  | The SIP address you want Twilio to route your calls to. This must be a `sip:` schema. `sips` is NOT supported. |
| `priority` | integer |  | The relative importance of the target. Can be an integer from 0 to 65535, inclusive, and the default is 10. The lowest number represents the most important target. |
| `weight` | integer |  | The value that determines the relative share of the load the Target should receive compared to other Targets with the same priority. Can be an integer from 1 to 65535, inclusive, and the default is 10. Targets with higher values receive more load than those with lower ones with the same priority. |
| `enabled` | boolean |  | Whether the target is enabled. The default is `true`. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## voice.v1.dialing_permissions

Type: object

## voice.v1.dialing_permissions.dialing_permissions_country

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_code` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `name` | string |  | The name of the country. |
| `continent` | string |  | The name of the continent in which the country is located. |
| `country_codes` | array of string |  | The E.164 assigned [country codes(s)](https://www.itu.int/itudoc/itu-t/ob-lists/icc/e164_763.html) |
| `low_risk_numbers_enabled` | boolean |  | Whether dialing to low-risk numbers is enabled. |
| `high_risk_special_numbers_enabled` | boolean |  | Whether dialing to high-risk special services numbers is enabled. These prefixes include number ranges allocated by the country and include premium numbers, special services, shared cost, and others |
| `high_risk_tollfraud_numbers_enabled` | boolean |  | Whether dialing to high-risk [toll fraud](https://www.twilio.com/blog/how-to-protect-your-account-from-toll-fraud-with-voice-dialing-geo-permissions-html) numbers is enabled. These prefixes include narrow number ranges that have a high-risk of international revenue sharing fraud (IRSF) attacks, also known as [toll fraud](https://www.twilio.com/blog/how-to-protect-your-account-from-toll-fraud-with-voice-dialing-geo-permissions-html). These prefixes are collected from anti-fraud databases and verified by analyzing calls on our network. These prefixes are not available for download and are updated frequently |
| `url` | string (uri) |  | The absolute URL of this resource. |
| `links` | object (uri-map) |  | A list of URLs related to this resource. |

## voice.v1.dialing_permissions.dialing_permissions_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `iso_code` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `name` | string |  | The name of the country. |
| `continent` | string |  | The name of the continent in which the country is located. |
| `country_codes` | array of string |  | The E.164 assigned [country codes(s)](https://www.itu.int/itudoc/itu-t/ob-lists/icc/e164_763.html) |
| `low_risk_numbers_enabled` | boolean |  | Whether dialing to low-risk numbers is enabled. |
| `high_risk_special_numbers_enabled` | boolean |  | Whether dialing to high-risk special services numbers is enabled. These prefixes include number ranges allocated by the country and include premium numbers, special services, shared cost, and others |
| `high_risk_tollfraud_numbers_enabled` | boolean |  | Whether dialing to high-risk [toll fraud](https://www.twilio.com/blog/how-to-protect-your-account-from-toll-fraud-with-voice-dialing-geo-permissions-html) numbers is enabled. These prefixes include narrow number ranges that have a high-risk of international revenue sharing fraud (IRSF) attacks, also known as [toll fraud](https://www.twilio.com/blog/how-to-protect-your-account-from-toll-fraud-with-voice-dialing-geo-permissions-html). These prefixes are collected from anti-fraud databases and verified by analyzing calls on our network. These prefixes are not available for download and are updated frequently |
| `url` | string (uri) |  | The absolute URL of this resource. |
| `links` | object (uri-map) |  | A list of URLs related to this resource. |

## voice.v1.dialing_permissions.dialing_permissions_country.dialing_permissions_hrs_prefixes

| Field | Type | Required | Description |
|---|---|---|---|
| `prefix` | string |  | A prefix is a contiguous number range for a block of E.164 numbers that includes the E.164 assigned country code. For example, a North American Numbering Plan prefix like `+1510720` written like `+1(510) 720` matches all numbers inclusive from `+1(510) 720-0000` to `+1(510) 720-9999`. |

## voice.v1.dialing_permissions.dialing_permissions_country_bulk_update

| Field | Type | Required | Description |
|---|---|---|---|
| `update_count` | integer |  | The number of countries updated |
| `update_request` | string |  | A bulk update request to change voice dialing country permissions stored as a URL-encoded, JSON array of update objects. For example : `[ { "iso_code": "GB", "low_risk_numbers_enabled": "true", "high_risk_special_numbers_enabled":"true", "high_risk_tollfraud_numbers_enabled": "false" } ]` |

## voice.v1.dialing_permissions.dialing_permissions_settings

| Field | Type | Required | Description |
|---|---|---|---|
| `dialing_permissions_inheritance` | boolean |  | `true` if the sub-account will inherit voice dialing permissions from the Master Project; otherwise `false`. |
| `url` | string (uri) |  | The absolute URL of this resource. |

## voice.v1.ip_record

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IP Record resource. |
| `sid` | string |  | The unique string that we created to identify the IP Record resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `ip_address` | string |  | An IP address in dotted decimal notation, IPv4 only. |
| `cidr_prefix_length` | integer |  | An integer representing the length of the [CIDR](https://tools.ietf.org/html/rfc4632) prefix to use with this IP address. By default the entire IP address is used, which for IPv4 is value 32. |
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## voice.v1.source_ip_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the IP Record resource. |
| `ip_record_sid` | string |  | The Twilio-provided string that uniquely identifies the IP Record resource to map from. |
| `sip_domain_sid` | string |  | The SID of the SIP Domain that the IP Record is mapped to. |
| `date_created` | string (date-time) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

