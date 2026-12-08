# Twilio - Messaging 1.0.0 — schemas

## brand_registrations_enum_brand_feedback

DEPRECATED. Feedback on how to improve brand score

Type: string enum: TAX_ID, STOCK_SYMBOL, NONPROFIT, GOVERNMENT_ENTITY, OTHERS

## brand_registrations_enum_identity_status

When a brand is registered, TCR will attempt to verify the identity of the brand based on the supplied information.

Type: string enum: SELF_DECLARED, UNVERIFIED, VERIFIED, VETTED_VERIFIED

## brand_registrations_enum_status

Brand Registration status. One of "PENDING", "APPROVED", "FAILED", "IN_REVIEW", "DELETION_PENDING", "DELETION_FAILED", "SUSPENDED".

Type: string enum: PENDING, APPROVED, FAILED, IN_REVIEW, DELETION_PENDING, DELETION_FAILED, SUSPENDED

## brand_vetting_enum_vetting_provider

The third-party provider that has conducted the vetting. One of “CampaignVerify” (Campaign Verify tokens) or “AEGIS” (Secondary Vetting).

Type: string enum: campaign-verify, aegis

## messaging.v1.brand_registrations

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string to identify Brand Registration. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Brand Registration resource. |
| `customer_profile_bundle_sid` | string |  | A2P Messaging Profile Bundle BundleSid. |
| `a2p_profile_bundle_sid` | string |  | A2P Messaging Profile Bundle BundleSid. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `brand_type` | string |  | Type of brand. One of: "STANDARD", "SOLE_PROPRIETOR". SOLE_PROPRIETOR is for the low volume, SOLE_PROPRIETOR campaign use case. There can only be one SOLE_PROPRIETOR campaign created per SOLE_PROPRIETOR brand. STANDARD is for all other campaign use cases. Multiple campaign use cases can be created per STANDARD brand. |
| `status` | `brand_registrations_enum_status` |  |  |
| `tcr_id` | string |  | Campaign Registry (TCR) Brand ID. Assigned only after successful brand registration. |
| `failure_reason` | string |  | DEPRECATED. A reason why brand registration has failed. Only applicable when status is FAILED. |
| `errors` | array of |  | A list of errors that occurred during the brand registration process. |
| `url` | string (uri) |  | The absolute URL of the Brand Registration resource. |
| `brand_score` | integer |  | The secondary vetting score if it was done. Otherwise, it will be the brand score if it's returned from TCR. It may be null if no score is available. |
| `brand_feedback` | array of `brand_registrations_enum_brand_feedback` |  | DEPRECATED. Feedback on how to improve brand score |
| `identity_status` | `brand_registrations_enum_identity_status` |  |  |
| `russell_3000` | boolean |  | Publicly traded company identified in the Russell 3000 Index |
| `government_entity` | boolean |  | Identified as a government entity |
| `tax_exempt_status` | string |  | Nonprofit organization tax-exempt status per section 501 of the U.S. tax code. |
| `skip_automatic_sec_vet` | boolean |  | A flag to disable automatic secondary vetting for brands which it would otherwise be done. |
| `mock` | boolean |  | A boolean that specifies whether brand should be a mock or not. If true, brand will be registered as a mock brand. Defaults to false if no value is provided. |
| `links` | object (uri-map) |  |  |

## messaging.v1.brand_registrations.brand_registration_otp

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Brand Registration resource. |
| `brand_registration_sid` | string |  | The unique string to identify Brand Registration of Sole Proprietor Brand |

## messaging.v1.brand_registrations.brand_vetting

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the vetting record. |
| `brand_sid` | string |  | The unique string to identify Brand Registration. |
| `brand_vetting_sid` | string |  | The Twilio SID of the third-party vetting record. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `vetting_id` | string |  | The unique identifier of the vetting from the third-party provider. |
| `vetting_class` | string |  | The type of vetting that has been conducted. One of “STANDARD” (Aegis) or “POLITICAL” (Campaign Verify). |
| `vetting_status` | string |  | The status of the import vetting attempt. One of “PENDING,” “SUCCESS,” or “FAILED”. |
| `vetting_provider` | `brand_vetting_enum_vetting_provider` |  |  |
| `url` | string (uri) |  | The absolute URL of the Brand Vetting resource. |

## messaging.v1.deactivation

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  | Returns an authenticated url that redirects to a file containing the deactivated numbers for the requested day. This url is valid for up to two minutes. |

## messaging.v1.domain_cert_v4

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `date_updated` | string (date-time) |  | Date that this Domain was last updated. |
| `date_expires` | string (date-time) |  | Date that the private certificate associated with this domain expires. You will need to update the certificate before that date to ensure your shortened links will continue to work. |
| `date_created` | string (date-time) |  | Date that this Domain was registered to the Twilio platform to create a new Domain object. |
| `domain_name` | string (uri) |  | Full url path for this domain. |
| `certificate_sid` | string |  | The unique string that we created to identify this Certificate resource. |
| `url` | string (uri) |  |  |
| `cert_in_validation` | object |  | Optional JSON field describing the status and upload date of a new certificate in the process of validation |

## messaging.v1.domain_config

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `config_sid` | string |  | The unique string that we created to identify the Domain config (prefix ZK). |
| `fallback_url` | string (uri) |  | Any requests we receive to this domain that do not match an existing shortened message will be redirected to the fallback url. These will likely be either expired messages, random misdirected traffic, or intentional scraping. |
| `callback_url` | string (uri) |  | URL to receive click events to your webhook whenever the recipients click on the shortened links. |
| `continue_on_failure` | boolean |  | Boolean field to set customer delivery preference when there is a failure in linkShortening service |
| `date_created` | string (date-time) |  | Date this Domain Config was created. |
| `date_updated` | string (date-time) |  | Date that this Domain Config was last updated. |
| `url` | string (uri) |  |  |
| `disable_https` | boolean |  | Customer's choice to send links with/without "https://" attached to shortened url. If true, messages will not be sent with https:// at the beginning of the url. If false, messages will be sent with https:// at the beginning of the url. False is the default behavior if it is not specified. |

## messaging.v1.domain_config_messaging_service

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `config_sid` | string |  | The unique string that we created to identify the Domain config (prefix ZK). |
| `messaging_service_sid` | string |  | The unique string that identifies the messaging service |
| `fallback_url` | string (uri) |  | Any requests we receive to this domain that do not match an existing shortened message will be redirected to the fallback url. These will likely be either expired messages, random misdirected traffic, or intentional scraping. |
| `callback_url` | string (uri) |  | URL to receive click events to your webhook whenever the recipients click on the shortened links. |
| `continue_on_failure` | boolean |  | Boolean field to set customer delivery preference when there is a failure in linkShortening service |
| `date_created` | string (date-time) |  | Date this Domain Config was created. |
| `date_updated` | string (date-time) |  | Date that this Domain Config was last updated. |
| `url` | string (uri) |  |  |

## messaging.v1.domain_dns_validation

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `is_valid` | boolean |  |  |
| `reason` | string |  |  |
| `url` | string (uri) |  |  |

## messaging.v1.external_campaign

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies a US A2P Compliance resource `QE2c6890da8086d771620e9b13fadeba0b`. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Campaign belongs to. |
| `campaign_id` | string |  | ID of the preregistered campaign. |
| `messaging_service_sid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) that the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## messaging.v1.linkshortening_messaging_service

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string identifies the domain resource |
| `messaging_service_sid` | string |  | The unique string that identifies the messaging service |
| `url` | string (uri) |  |  |

## messaging.v1.linkshortening_messaging_service_domain_association

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `messaging_service_sid` | string |  | The unique string that identifies the messaging service |
| `url` | string (uri) |  |  |

## messaging.v1.request_managed_cert

| Field | Type | Required | Description |
|---|---|---|---|
| `domain_sid` | string |  | The unique string that we created to identify the Domain resource. |
| `date_updated` | string (date-time) |  | Date that this Domain was last updated. |
| `date_created` | string (date-time) |  | Date that this Domain was registered to the Twilio platform to create a new Domain object. |
| `date_expires` | string (date-time) |  | Date that the private certificate associated with this domain expires. This is the expiration date of your existing cert. |
| `domain_name` | string (uri) |  | Full url path for this domain. |
| `certificate_sid` | string |  | The unique string that we created to identify this Certificate resource. |
| `url` | string (uri) |  |  |
| `managed` | boolean |  | A boolean flag indicating if the certificate is managed by Twilio. |
| `requesting` | boolean |  | A boolean flag indicating if a managed certificate needs to be fulfilled by Twilio. |

## messaging.v1.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `inbound_request_url` | string (uri) |  | The URL we call using `inbound_method` when a message is received by any phone number or short code in the Service. When this property is `null`, receiving inbound messages is disabled. All messages sent to the Twilio phone number or short code will not be logged and received on the Account. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `inbound_request_url` defined for the Messaging Service. |
| `inbound_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `inbound_request_url`. Can be `GET` or `POST`. |
| `fallback_url` | string (uri) |  | The URL that we call using `fallback_method` if an error occurs while retrieving or executing the TwiML from the Inbound Request URL. If the `use_inbound_webhook_on_number` field is enabled then the webhook url defined on the phone number will override the `fallback_url` defined for the Messaging Service. |
| `fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `fallback_url`. Can be: `GET` or `POST`. |
| `status_callback` | string (uri) |  | The URL we call to [pass status updates](https://www.twilio.com/docs/sms/api/message-resource#message-status-values) about message delivery. |
| `sticky_sender` | boolean |  | Whether to enable [Sticky Sender](https://www.twilio.com/docs/messaging/services#sticky-sender) on the Service instance. |
| `mms_converter` | boolean |  | Whether to enable the [MMS Converter](https://www.twilio.com/docs/messaging/services#mms-converter) for messages sent through the Service instance. |
| `smart_encoding` | boolean |  | Whether to enable [Smart Encoding](https://www.twilio.com/docs/messaging/services#smart-encoding) for messages sent through the Service instance. |
| `scan_message_content` | `service_enum_scan_message_content` |  |  |
| `fallback_to_long_code` | boolean |  | [OBSOLETE] Former feature used to fallback to long code sender after certain short code message failures. |
| `area_code_geomatch` | boolean |  | Whether to enable [Area Code Geomatch](https://www.twilio.com/docs/messaging/services#area-code-geomatch) on the Service Instance. |
| `synchronous_validation` | boolean |  | Reserved. |
| `validity_period` | integer |  | How long, in seconds, messages sent from the Service are valid. Can be an integer from `1` to `36,000`. Default value is `36,000`. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |
| `links` | object (uri-map) |  | The absolute URLs of related resources. |
| `usecase` | string |  | A string that describes the scenario in which the Messaging Service will be used. Possible values are `notifications`, `marketing`, `verification`, `discussion`, `poll`, `undeclared`. |
| `us_app_to_person_registered` | boolean |  | Whether US A2P campaign is registered for this Service. |
| `use_inbound_webhook_on_number` | boolean |  | A boolean value that indicates either the webhook url configured on the phone number will be used or `inbound_request_url`/`fallback_url` url will be called when a message is received from the phone number. If this field is enabled then the webhook url defined on the phone number will override the `inbound_request_url`/`fallback_url` defined for the Messaging Service. |

## messaging.v1.service.addons

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the add on resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the add on resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `add_on_type_sid` | string |  | The SID that identifies the add on type. |
| `add_on_config` | string |  | The config of the add on in JSON string format. |
| `url` | string (uri) |  | The absolute URL of the add on resource. |

## messaging.v1.service.alpha_sender

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AlphaSender resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AlphaSender resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `alpha_sender` | string |  | The Alphanumeric Sender ID string. |
| `capabilities` | array of string |  | An array of values that describe whether the number can receive calls or messages. Can be: `SMS`. |
| `url` | string (uri) |  | The absolute URL of the AlphaSender resource. |

## messaging.v1.service.channel_sender

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ChannelSender resource. |
| `messaging_service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/messaging/services) the resource is associated with. |
| `sid` | string |  | The unique string that we created to identify the ChannelSender resource. |
| `sender` | string |  | The unique string that identifies the sender e.g whatsapp:+123456XXXX. |
| `sender_type` | string |  | A string value that identifies the sender type e.g WhatsApp, Messenger. |
| `country_code` | string |  | The 2-character [ISO Country Code](https://www.iso.org/iso-3166-country-codes.html) of the number. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the ChannelSender resource. |

## messaging.v1.service.circuit_breaker

A sender circuit breaker (RCS gradual rollout throttle) of a Messaging Service, as shown in the RCS gradual rollout UI.

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string | yes | The SID of the Account that owns the Messaging Service. |
| `messaging_service_sid` | string | yes | The SID of the Messaging Service. |
| `sender_sid` | string | yes | The SID of the sender the circuit breaker throttles. |
| `mcc` | string |  | Mobile country code, or null for every network. |
| `mnc` | string |  | Mobile network code, or null for every network. |
| `throttle` | number (double) | yes | Share of traffic, from 0 to 1, the sender is throttled to. |
| `date_created` | string (date-time) | yes | When the circuit breaker was created. |
| `date_updated` | string (date-time) | yes | When the circuit breaker was last updated. |

## messaging.v1.service.circuit_breaker_bulk_upsert_item

A circuit breaker of a bulk upsert. An MNC requires an MCC.

| Field | Type | Required | Description |
|---|---|---|---|
| `mcc` | string |  | Mobile country code, three digits. Leave out or null for every network. |
| `mnc` | string |  | Mobile network code, three digits. Leave out or null for every network of the MCC. |
| `throttle` | number (double) | yes | Share of traffic, from 0 to 1, the sender is throttled to. |

## messaging.v1.service.circuit_breaker_bulk_upsert_request

Request body for creating or updating several circuit breakers of a sender at once.

| Field | Type | Required | Description |
|---|---|---|---|
| `circuit_breakers` | array of `messaging.v1.service.circuit_breaker_bulk_upsert_item` | yes | Circuit breakers to set. Each MCC and MNC pair may appear once. |

## messaging.v1.service.circuit_breaker_delete_count

Number of circuit breakers deleted.

Type: integer (int32)

## messaging.v1.service.circuit_breaker_upsert

The sender circuit breaker (RCS gradual rollout throttle) that was created or updated, as set from the RCS gradual rollout UI.

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string | yes | The SID of the Account that owns the Messaging Service. |
| `messaging_service_sid` | string | yes | The SID of the Messaging Service. |
| `sender_sid` | string | yes | The SID of the sender the circuit breaker throttles. |
| `mcc` | string |  | Mobile country code, or null for every network. |
| `mnc` | string |  | Mobile network code, or null for every network. |
| `throttle` | number (double) | yes | Share of traffic, from 0 to 1, the sender is throttled to. |

## messaging.v1.service.circuit_breaker_upsert_request

Request body for creating or updating a sender circuit breaker.

| Field | Type | Required | Description |
|---|---|---|---|
| `mcc` | string |  | Mobile country code, three digits. Leave out for every network. |
| `mnc` | string |  | Mobile network code, three digits. Leave out for every network. |
| `throttle` | number (double) | yes | Share of traffic, from 0 to 1, the sender is throttled to. |

## messaging.v1.service.destination_alpha_sender

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the AlphaSender resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AlphaSender resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `alpha_sender` | string |  | The Alphanumeric Sender ID string. |
| `capabilities` | array of string |  | An array of values that describe whether the number can receive calls or messages. Can be: `SMS`. |
| `url` | string (uri) |  | The absolute URL of the AlphaSender resource. |
| `iso_country_code` | string |  | The Two Character ISO Country Code the Alphanumeric Sender ID will be used for. For Default Alpha Senders that work across countries, this value will be an empty string |

## messaging.v1.service.generic_sender

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID to identify the number or channel sender resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the number or channel sender resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sender` | string |  | The unique string that identifies the number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format or the channel sender e.g whatsapp:+123456XXXX. |
| `sender_type` | string |  | A string value that identifies the number or channel sender type e.g AlphaSenderId, LongCode, ShortCode, Whatsapp, RCS. |
| `country_code` | string |  | The 2-character [ISO Country Code](https://www.iso.org/iso-3166-country-codes.html) of the number or channel sender. |
| `capabilities` | array of string |  | The capabilities of the number or channel sender (e.g. SMS, MMS, Voice). Populated for phone-number senders; empty for channel senders which have a standardized capability. |

## messaging.v1.service.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the PhoneNumber resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the PhoneNumber resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `country_code` | string |  | The 2-character [ISO Country Code](https://www.iso.org/iso-3166-country-codes.html) of the number. |
| `capabilities` | array of string |  | An array of values that describe whether the number can receive calls or messages. Can be: `Voice`, `SMS`, and `MMS`. |
| `url` | string (uri) |  | The absolute URL of the PhoneNumber resource. |

## messaging.v1.service.service_for_number

| Field | Type | Required | Description |
|---|---|---|---|
| `number_sid` | string |  | The SID to identify the number resource. |
| `sid` | string |  | The SID of the messaging service that the phone number is in. |
| `friendly_name` | string |  | The string that you assigned to describe the messaging service resource. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |

## messaging.v1.service.short_code

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the ShortCode resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ShortCode resource. |
| `service_sid` | string |  | The SID of the [Service](https://www.twilio.com/docs/chat/rest/service-resource) the resource is associated with. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `short_code` | string |  | The [E.164](https://www.twilio.com/docs/glossary/what-e164) format of the short code. |
| `country_code` | string |  | The 2-character [ISO Country Code](https://www.iso.org/iso-3166-country-codes.html) of the number. |
| `capabilities` | array of string |  | An array of values that describe whether the number can receive calls or messages. Can be: `SMS` and `MMS`. |
| `url` | string (uri) |  | The absolute URL of the ShortCode resource. |

## messaging.v1.service.us_app_to_person

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies a US A2P Compliance resource `QE2c6890da8086d771620e9b13fadeba0b`. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Campaign belongs to. |
| `brand_registration_sid` | string |  | The unique string to identify the A2P brand. |
| `messaging_service_sid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) that the resource is associated with. |
| `description` | string |  | A short description of what this SMS campaign does. Min length: 40 characters. Max length: 4096 characters. |
| `message_samples` | array of string |  | An array of sample message strings, min two and max five. Min length for each sample: 20 chars. Max length for each sample: 1024 chars. |
| `us_app_to_person_usecase` | string |  | A2P Campaign Use Case. Examples: [ 2FA, EMERGENCY, MARKETING, SOLE_PROPRIETOR...]. SOLE_PROPRIETOR campaign use cases can only be created by SOLE_PROPRIETOR Brands, and there can only be one SOLE_PROPRIETOR campaign created per SOLE_PROPRIETOR Brand. |
| `has_embedded_links` | boolean |  | Indicate that this SMS campaign will send messages that contain links. |
| `has_embedded_phone` | boolean |  | Indicates that this SMS campaign will send messages that contain phone numbers. |
| `subscriber_opt_in` | boolean |  | A boolean that specifies whether campaign has Subscriber Optin or not. |
| `age_gated` | boolean |  | A boolean that specifies whether campaign is age gated or not. |
| `direct_lending` | boolean |  | A boolean that specifies whether campaign allows direct lending or not. |
| `campaign_status` | string |  | Campaign status. Examples: IN_PROGRESS, VERIFIED, FAILED. |
| `campaign_id` | string |  | The Campaign Registry (TCR) Campaign ID. |
| `is_externally_registered` | boolean |  | Indicates whether the campaign was registered externally or not. |
| `rate_limits` | object |  | Rate limit and/or classification set by each carrier, Ex. AT&T or T-Mobile. |
| `message_flow` | string |  | Details around how a consumer opts-in to their campaign, therefore giving consent to receive their messages. If multiple opt-in methods can be used for the same campaign, they must all be listed. 40 character minimum. 2048 character maximum. |
| `opt_in_message` | string |  | If end users can text in a keyword to start receiving messages from this campaign, the auto-reply messages sent to the end users must be provided. The opt-in response should include the Brand name, confirmation of opt-in enrollment to a recurring message campaign, how to get help, and clear description of how to opt-out. This field is required if end users can text in a keyword to start receiving messages from this campaign. 20 character minimum. 320 character maximum. |
| `opt_out_message` | string |  | Upon receiving the opt-out keywords from the end users, Twilio customers are expected to send back an auto-generated response, which must provide acknowledgment of the opt-out request and confirmation that no further messages will be sent. It is also recommended that these opt-out messages include the brand name. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `help_message` | string |  | When customers receive the help keywords from their end users, Twilio customers are expected to send back an auto-generated response; this may include the brand name and additional support contact information. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `opt_in_keywords` | array of string |  | If end users can text in a keyword to start receiving messages from this campaign, those keywords must be provided. This field is required if end users can text in a keyword to start receiving messages from this campaign. Values must be alphanumeric. 255 character maximum. |
| `opt_out_keywords` | array of string |  | End users should be able to text in a keyword to stop receiving messages from this campaign. Those keywords must be provided. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `help_keywords` | array of string |  | End users should be able to text in a keyword to receive help. Those keywords must be provided as part of the campaign registration request. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the US App to Person resource. |
| `mock` | boolean |  | A boolean that specifies whether campaign is a mock or not. Mock campaigns will be automatically created if using a mock brand. Mock campaigns should only be used for testing purposes. |
| `errors` | array of |  | Details indicating why a campaign registration failed. These errors can indicate one or more fields that were incorrect or did not meet review requirements. |

## messaging.v1.service.us_app_to_person_response

Type: oneOf(`messaging.v1.service.us_app_to_person`, `messaging.v1.service.us_app_to_person_v2`)

## messaging.v1.service.us_app_to_person_usecase

| Field | Type | Required | Description |
|---|---|---|---|
| `us_app_to_person_usecases` | array of |  | Human readable name, code, description and post_approval_required (indicates whether or not post approval is required for this Use Case) of A2P Campaign Use Cases. |

## messaging.v1.service.us_app_to_person_v2

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies a US A2P Compliance resource `QE2c6890da8086d771620e9b13fadeba0b`. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Campaign belongs to. |
| `brand_registration_sid` | string |  | The unique string to identify the A2P brand. |
| `messaging_service_sid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) that the resource is associated with. |
| `description` | string |  | A short description of what this SMS campaign does. Min length: 40 characters. Max length: 4096 characters. |
| `message_samples` | array of string |  | An array of sample message strings, min two and max five. Min length for each sample: 20 chars. Max length for each sample: 1024 chars. |
| `us_app_to_person_usecase` | string |  | A2P Campaign Use Case. Examples: [ 2FA, EMERGENCY, MARKETING, SOLE_PROPRIETOR...]. SOLE_PROPRIETOR campaign use cases can only be created by SOLE_PROPRIETOR Brands, and there can only be one SOLE_PROPRIETOR campaign created per SOLE_PROPRIETOR Brand. |
| `has_embedded_links` | boolean |  | Indicate that this SMS campaign will send messages that contain links. |
| `has_embedded_phone` | boolean |  | Indicates that this SMS campaign will send messages that contain phone numbers. |
| `subscriber_opt_in` | boolean |  | A boolean that specifies whether campaign has Subscriber Optin or not. |
| `age_gated` | boolean |  | A boolean that specifies whether campaign is age gated or not. |
| `direct_lending` | boolean |  | A boolean that specifies whether campaign allows direct lending or not. |
| `campaign_status` | string |  | Campaign status. Examples: IN_PROGRESS, VERIFIED, FAILED. |
| `campaign_id` | string |  | The Campaign Registry (TCR) Campaign ID. |
| `is_externally_registered` | boolean |  | Indicates whether the campaign was registered externally or not. |
| `rate_limits` | object |  | Rate limit and/or classification set by each carrier, Ex. AT&T or T-Mobile. |
| `message_flow` | string |  | Details around how a consumer opts-in to their campaign, therefore giving consent to receive their messages. If multiple opt-in methods can be used for the same campaign, they must all be listed. 40 character minimum. 2048 character maximum. |
| `opt_in_message` | string |  | If end users can text in a keyword to start receiving messages from this campaign, the auto-reply messages sent to the end users must be provided. The opt-in response should include the Brand name, confirmation of opt-in enrollment to a recurring message campaign, how to get help, and clear description of how to opt-out. This field is required if end users can text in a keyword to start receiving messages from this campaign. 20 character minimum. 320 character maximum. |
| `opt_out_message` | string |  | Upon receiving the opt-out keywords from the end users, Twilio customers are expected to send back an auto-generated response, which must provide acknowledgment of the opt-out request and confirmation that no further messages will be sent. It is also recommended that these opt-out messages include the brand name. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `help_message` | string |  | When customers receive the help keywords from their end users, Twilio customers are expected to send back an auto-generated response; this may include the brand name and additional support contact information. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `opt_in_keywords` | array of string |  | If end users can text in a keyword to start receiving messages from this campaign, those keywords must be provided. This field is required if end users can text in a keyword to start receiving messages from this campaign. Values must be alphanumeric. 255 character maximum. |
| `opt_out_keywords` | array of string |  | End users should be able to text in a keyword to stop receiving messages from this campaign. Those keywords must be provided. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `help_keywords` | array of string |  | End users should be able to text in a keyword to receive help. Those keywords must be provided as part of the campaign registration request. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the US App to Person resource. |
| `mock` | boolean |  | A boolean that specifies whether campaign is a mock or not. Mock campaigns will be automatically created if using a mock brand. Mock campaigns should only be used for testing purposes. |
| `errors` | array of |  | Details indicating why a campaign registration failed. These errors can indicate one or more fields that were incorrect or did not meet review requirements. |
| `privacy_policy_url` | string (uri) | yes | The URL of the privacy policy for the campaign. |
| `terms_and_conditions_url` | string (uri) | yes | The URL of the terms and conditions for the campaign. |

## messaging.v1.tollfree_verification

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string to identify Tollfree Verification. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Tollfree Verification resource. |
| `customer_profile_sid` | string |  | Customer's Profile Bundle BundleSid. |
| `trust_product_sid` | string |  | Tollfree TrustProduct Bundle BundleSid. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `regulated_item_sid` | string |  | The SID of the Regulated Item. |
| `business_name` | string |  | The name of the business or organization using the Tollfree number. |
| `business_street_address` | string |  | The address of the business or organization using the Tollfree number. |
| `business_street_address2` | string |  | The address of the business or organization using the Tollfree number. |
| `business_city` | string |  | The city of the business or organization using the Tollfree number. |
| `business_state_province_region` | string |  | The state/province/region of the business or organization using the Tollfree number. |
| `business_postal_code` | string |  | The postal code of the business or organization using the Tollfree number. |
| `business_country` | string |  | The country of the business or organization using the Tollfree number. |
| `business_website` | string |  | The website of the business or organization using the Tollfree number. |
| `business_contact_first_name` | string |  | The first name of the contact for the business or organization using the Tollfree number. |
| `business_contact_last_name` | string |  | The last name of the contact for the business or organization using the Tollfree number. |
| `business_contact_email` | string |  | The email address of the contact for the business or organization using the Tollfree number. |
| `business_contact_phone` | string (phone-number) |  | The E.164 formatted phone number of the contact for the business or organization using the Tollfree number. |
| `notification_email` | string |  | The email address to receive the notification about the verification result. . |
| `use_case_categories` | `tollfree_verification_enum_use_case_categories` |  |  |
| `use_case_summary` | string |  | Use this to further explain how messaging is used by the business or organization. |
| `production_message_sample` | string |  | An example of message content, i.e. a sample message. |
| `opt_in_image_urls` | array of string |  | Link to an image that shows the opt-in workflow. Multiple images allowed and must be a publicly hosted URL. |
| `opt_in_type` | `tollfree_verification_enum_opt_in_type` |  |  |
| `message_volume` | string |  | Estimate monthly volume of messages from the Tollfree Number. |
| `additional_information` | string |  | Additional information to be provided for verification. |
| `tollfree_phone_number_sid` | string |  | The SID of the Phone Number associated with the Tollfree Verification. |
| `tollfree_phone_number` | string (phone-number) |  | The E.164 formatted toll-free phone number associated with the verification. |
| `status` | `tollfree_verification_enum_status` |  |  |
| `url` | string (uri) |  | The absolute URL of the Tollfree Verification resource. |
| `rejection_reason` | string |  | The rejection reason given when a Tollfree Verification has been rejected. |
| `error_code` | integer |  | The error code given when a Tollfree Verification has been rejected. |
| `edit_expiration` | string (date-time) |  | The date and time when the ability to edit a rejected verification expires. |
| `edit_allowed` | boolean |  | If a rejected verification is allowed to be edited/resubmitted. Some rejection reasons allow editing and some do not. |
| `business_registration_number` | string |  | A legally recognized business registration number |
| `business_registration_authority` | `tollfree_verification_enum_business_registration_authority` |  |  |
| `business_registration_country` | string |  | Country business is registered in |
| `business_type` | `tollfree_verification_enum_business_type` |  |  |
| `business_registration_phone_number` | string |  | The E.164 formatted number associated with the business. |
| `doing_business_as` | string |  | Trade name, sub entity, or downstream business name of business being submitted for verification |
| `opt_in_confirmation_message` | string |  | The confirmation message sent to users when they opt in to receive messages. |
| `help_message_sample` | string |  | A sample help message provided to users. |
| `privacy_policy_url` | string (uri) |  | The URL to the privacy policy for the business or organization. |
| `terms_and_conditions_url` | string (uri) |  | The URL of the terms and conditions for the business or organization. |
| `age_gated_content` | boolean |  | Indicates if the content is age gated. |
| `opt_in_keywords` | array of string |  | List of keywords that users can send to opt in or out of messages. |
| `rejection_reasons` | array of |  | A list of rejection reasons and codes describing why a Tollfree Verification has been rejected. |
| `resource_links` | object |  | The URLs of the documents associated with the Tollfree Verification resource. |
| `external_reference_id` | string |  | An optional external reference ID supplied by customer and echoed back on status retrieval. |
| `vetting_id` | string |  |  |
| `vetting_provider` | `tollfree_verification_enum_vetting_provider` |  |  |
| `vetting_id_expiration` | string (date-time) |  |  |

## messaging.v1.usecase

| Field | Type | Required | Description |
|---|---|---|---|
| `usecases` | array of |  | Human readable use case details (usecase, description and purpose) of Messaging Service Use Cases. |

## service_enum_scan_message_content

Reserved.

Type: string enum: inherit, enable, disable

## tollfree_verification_enum_business_registration_authority

The organizational authority for business registrations. Required for all business types except SOLE_PROPRIETOR.

Type: string enum: EIN, CBN, CRN, PROVINCIAL_NUMBER, VAT, ACN, ABN, BRN, SIREN, SIRET, NZBN, USt-IdNr

## tollfree_verification_enum_business_type

The type of business, valid values are PRIVATE_PROFIT, PUBLIC_PROFIT, NON_PROFIT, SOLE_PROPRIETOR, GOVERNMENT. Required field.

Type: string enum: PRIVATE_PROFIT, PUBLIC_PROFIT, SOLE_PROPRIETOR, NON_PROFIT, GOVERNMENT

## tollfree_verification_enum_opt_in_type

Describe how a user opts-in to text messages.

Type: string enum: VERBAL, WEB_FORM, PAPER_FORM, VIA_TEXT, MOBILE_QR_CODE, IMPORT, IMPORT_PLEASE_REPLACE

## tollfree_verification_enum_status

The compliance status of the Tollfree Verification record.

Type: string enum: PENDING_REVIEW, IN_REVIEW, TWILIO_APPROVED, TWILIO_REJECTED

## tollfree_verification_enum_use_case_categories

The category of the use case for the Tollfree Number. List as many as are applicable.

Type: array of string enum: TWO_FACTOR_AUTHENTICATION, ACCOUNT_NOTIFICATIONS, CUSTOMER_CARE, CHARITY_NONPROFIT, DELIVERY_NOTIFICATIONS, FRAUD_ALERT_MESSAGING, EVENTS, HIGHER_EDUCATION, K12, MARKETING, POLLING_AND_VOTING_NON_POLITICAL, POLITICAL_ELECTION_CAMPAIGNS

## tollfree_verification_enum_vetting_provider

The third-party political vetting provider.

Type: string enum: CAMPAIGN_VERIFY

