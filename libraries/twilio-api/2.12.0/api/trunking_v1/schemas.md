# Twilio - Trunking 1.0.0 — schemas

## phone_number_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio and, if so, what type. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## recording_enum_recording_mode

The recording mode for the trunk. Can be do-not-record (default), record-from-ringing, record-from-answer, record-from-ringing-dual, or record-from-answer-dual.

Type: string enum: do-not-record, record-from-ringing, record-from-answer, record-from-ringing-dual, record-from-answer-dual

## recording_enum_recording_trim

The recording trim setting for the trunk. Can be do-not-trim (default) or trim-silence.

Type: string enum: trim-silence, do-not-trim

## trunk_enum_transfer_caller_id

Caller Id for transfer target. Can be: `from-transferee` (default) or `from-transferor`.

Type: string enum: from-transferee, from-transferor

## trunk_enum_transfer_setting

The call transfer settings for the trunk. Can be: `enable-all`, `sip-only` and `disable-all`. See [Transfer](https://www.twilio.com/docs/sip-trunking/call-transfer) for more information.

Type: string enum: disable-all, enable-all, sip-only

## trunking.v1.trunk

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Trunk resource. |
| `domain_name` | string |  | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and `-` and must end with `pstn.twilio.com`. See [Termination Settings](https://www.twilio.com/docs/sip-trunking#termination) for more information. |
| `disaster_recovery_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call the `disaster_recovery_url`. Can be: `GET` or `POST`. |
| `disaster_recovery_url` | string (uri) |  | The URL we call using the `disaster_recovery_method` if an error occurs while sending SIP traffic towards the configured Origination URL. We retrieve TwiML from this URL and execute the instructions like any other normal TwiML call. See [Disaster Recovery](https://www.twilio.com/docs/sip-trunking#disaster-recovery) for more information. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `secure` | boolean |  | Whether Secure Trunking is enabled for the trunk. If enabled, all calls going through the trunk will be secure using SRTP for media and TLS for signaling. If disabled, then RTP will be used for media. See [Secure Trunking](https://www.twilio.com/docs/sip-trunking#securetrunking) for more information. |
| `recording` | object |  | The recording settings for the trunk. Can be: `do-not-record`, `record-from-ringing`, `record-from-answer`. If set to `record-from-ringing` or `record-from-answer`, all calls going through the trunk will be recorded. The only way to change recording parameters is on a sub-resource of a Trunk after it has been created. e.g.`/Trunks/[Trunk_SID]/Recording -XPOST -d'Mode=record-from-answer'`. See [Recording](https://www.twilio.com/docs/sip-trunking#recording) for more information. |
| `transfer_mode` | `trunk_enum_transfer_setting` |  |  |
| `transfer_caller_id` | `trunk_enum_transfer_caller_id` |  |  |
| `cnam_lookup_enabled` | boolean |  | Whether Caller ID Name (CNAM) lookup is enabled for the trunk. If enabled, all inbound calls to the SIP Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `auth_type` | string |  | The types of authentication mapped to the domain. Can be: `IP_ACL` and `CREDENTIAL_LIST`. If both are mapped, the values are returned in a comma delimited list. If empty, the domain will not receive any traffic. |
| `symmetric_rtp_enabled` | boolean |  | Whether Symmetric RTP is enabled for the trunk. When Symmetric RTP is disabled, Twilio will send RTP to the destination negotiated in the SDP. Disabling Symmetric RTP is considered to be more secure and therefore recommended. See [Symmetric RTP](https://www.twilio.com/docs/sip-trunking#symmetric-rtp) for more information. |
| `auth_type_set` | array of string |  | Reserved. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sid` | string |  | The unique string that we created to identify the Trunk resource. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## trunking.v1.trunk.credential_list

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialList resource. |
| `sid` | string |  | The unique string that we created to identify the CredentialList resource. |
| `trunk_sid` | string |  | The SID of the Trunk the credential list in associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## trunking.v1.trunk.ip_access_control_list

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IpAccessControlList resource. |
| `sid` | string |  | The unique string that we created to identify the IpAccessControlList resource. |
| `trunk_sid` | string |  | The SID of the Trunk the resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## trunking.v1.trunk.origination_url

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OriginationUrl resource. |
| `sid` | string |  | The unique string that we created to identify the OriginationUrl resource. |
| `trunk_sid` | string |  | The SID of the Trunk that owns the Origination URL. |
| `weight` | integer |  | The value that determines the relative share of the load the URI should receive compared to other URIs with the same priority. Can be an integer from 1 to 65535, inclusive, and the default is 10. URLs with higher values receive more load than those with lower ones with the same priority. |
| `enabled` | boolean |  | Whether the URL is enabled. The default is `true`. |
| `sip_url` | string (uri) |  | The SIP address you want Twilio to route your Origination calls to. This must be a `sip:` schema. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `priority` | integer |  | The relative importance of the URI. Can be an integer from 0 to 65535, inclusive, and the default is 10. The lowest number represents the most important URI. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## trunking.v1.trunk.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the PhoneNumber resource. |
| `address_requirements` | `phone_number_enum_address_requirement` |  |  |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `sid` | string |  | The unique string that we created to identify the PhoneNumber resource. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call using the `sms_fallback_method` when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call using the `sms_method` when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice URLs and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice URLs and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database ($0.01 per look up). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method that we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call using the `voice_fallback_method` when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call using the `voice_method` when the phone number receives a call. The `voice_url` is not be used if a `voice_application_sid` or a `trunk_sid` is set. |

## trunking.v1.trunk.recording

| Field | Type | Required | Description |
|---|---|---|---|
| `mode` | `recording_enum_recording_mode` |  |  |
| `trim` | `recording_enum_recording_trim` |  |  |

