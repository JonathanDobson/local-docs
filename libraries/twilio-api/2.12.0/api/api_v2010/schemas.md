# Twilio - Api 1.0.0 — schemas

## account_enum_status

The status of this account. Usually `active`, but can be `suspended` or `closed`.

Type: string enum: active, suspended, closed

## account_enum_type

The type of this account. Either `Trial` or `Full` if it's been upgraded

Type: string enum: Trial, Full

## api.v2010.account

| Field | Type | Required | Description |
|---|---|---|---|
| `auth_token` | string |  | The authorization token for this account. This token should be kept a secret, so no sharing. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this account was created, in GMT in RFC 2822 format |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this account was last updated, in GMT in RFC 2822 format. |
| `friendly_name` | string |  | A human readable description of this account, up to 64 characters long. By default the FriendlyName is your email address. |
| `owner_account_sid` | string |  | The unique 34 character id that represents the parent of this account. The OwnerAccountSid of a parent account is it's own sid. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `status` | `account_enum_status` |  |  |
| `subresource_uris` | object (uri-map) |  | A Map of various subresources available for the given Account Instance |
| `type` | `account_enum_type` |  |  |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.address

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is responsible for the Address resource. |
| `city` | string |  | The city in which the address is located. |
| `customer_name` | string |  | The name associated with the address.This property has a maximum length of 16 4-byte characters, or 21 3-byte characters. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `iso_country` | string (iso-country-code) |  | The ISO country code of the address. |
| `postal_code` | string |  | The postal code of the address. |
| `region` | string |  | The state or region of the address. |
| `sid` | string |  | The unique string that that we created to identify the Address resource. |
| `street` | string |  | The number and street address of the address. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `emergency_enabled` | boolean |  | Whether emergency calling has been enabled on this number. |
| `validated` | boolean |  | Whether the address has been validated to comply with local regulation. In countries that require valid addresses, an invalid address will not be accepted. `true` indicates the Address has been validated. `false` indicate the country doesn't require validation or the Address is not valid. |
| `verified` | boolean |  | Whether the address has been verified to comply with regulation. In countries that require valid addresses, an invalid address will not be accepted. `true` indicates the Address has been verified. `false` indicate the country doesn't require verified or the Address is not valid. |
| `street_secondary` | string |  | The additional number and street address of the address. |

## api.v2010.account.address.dependent_phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the DependentPhoneNumber resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the DependentPhoneNumber resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `voice_url` | string (uri) |  | The URL we call when the phone number receives a call. The `voice_url` will not be used if a `voice_application_sid` or a `trunk_sid` is set. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database. Can be: `true` or `false`. Caller ID lookups can cost $0.01 each. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `address_requirements` | `dependent_phone_number_enum_address_requirement` |  |  |
| `capabilities` | object |  | The set of Boolean properties that indicates whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `emergency_status` | `dependent_phone_number_enum_emergency_status` |  |  |
| `emergency_address_sid` | string |  | The SID of the emergency address configuration that we use for emergency calling from the phone number. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.application

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Application resource. |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `message_status_callback` | string (uri) |  | The URL we call using a POST method to send message status information to your application. |
| `sid` | string |  | The unique string that that we created to identify the Application resource. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_status_callback` | string (uri) |  | The URL we call using a POST method to send status information to your application about SMS messages that refer to the application. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database (additional charges apply). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call when the phone number assigned to this application receives a call. |
| `public_application_connect_enabled` | boolean |  | Whether to allow other Twilio accounts to dial this applicaton using Dial verb. Can be: `true` or `false`. |

## api.v2010.account.authorized_connect_app

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the AuthorizedConnectApp resource. |
| `connect_app_company_name` | string |  | The company name set for the Connect App. |
| `connect_app_description` | string |  | A detailed description of the Connect App. |
| `connect_app_friendly_name` | string |  | The name of the Connect App. |
| `connect_app_homepage_url` | string (uri) |  | The public URL for the Connect App. |
| `connect_app_sid` | string |  | The SID that we assigned to the Connect App. |
| `permissions` | array of `authorized_connect_app_enum_permission` |  | The set of permissions that you authorized for the Connect App. Can be: `get-all` or `post-all`. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.available_phone_number_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country_code` | string (iso-country-code) |  | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country. |
| `country` | string |  | The name of the country. |
| `uri` | string (uri) |  | The URI of the Country resource, relative to `https://api.twilio.com`. |
| `beta` | boolean |  | Whether all phone numbers available in the country are new to the Twilio platform. `true` if they are and `false` if all numbers are not in the Twilio Phone Number Beta program. |
| `subresource_uris` | object (uri-map) |  | A list of related AvailablePhoneNumber resources identified by their URIs relative to `https://api.twilio.com`. |

## api.v2010.account.available_phone_number_country.available_phone_number_local

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_machine_to_machine

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_mobile

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_national

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_shared_cost

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_toll_free

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.available_phone_number_country.available_phone_number_voip

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string (phone-number) |  | A formatted version of the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `lata` | string |  | The [LATA](https://en.wikipedia.org/wiki/Local_access_and_transport_area) of this phone number. Available for only phone numbers from the US and Canada. |
| `locality` | string |  | The locality or city of this phone number's location. |
| `rate_center` | string |  | The [rate center](https://en.wikipedia.org/wiki/Telephone_exchange) of this phone number. Available for only phone numbers from the US and Canada. |
| `latitude` | number |  | The latitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `longitude` | number |  | The longitude of this phone number's location. Available for only phone numbers from the US and Canada. |
| `region` | string |  | The two-letter state or province abbreviation of this phone number's location. Available for only phone numbers from the US and Canada. |
| `postal_code` | string |  | The postal or ZIP code of this phone number's location. Available for only phone numbers from the US and Canada. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of this phone number. |
| `address_requirements` | string |  | The type of [Address](https://www.twilio.com/docs/usage/api/address) resource the phone number requires. Can be: `none`, `any`, `local`, or `foreign`. `none` means no address is required. `any` means an address is required, but it can be anywhere in the world. `local` means an address in the phone number's country is required. `foreign` means an address outside of the phone number's country is required. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are: `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |

## api.v2010.account.balance

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `balance` | string |  | The balance of the Account, in units specified by the unit parameter. Balance changes may not be reflected immediately. Child accounts do not contain balance information |
| `currency` | string |  | The units of currency for the account balance |

## api.v2010.account.call

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify this Call resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in UTC that this resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in UTC that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `parent_call_sid` | string |  | The SID that identifies the call that created this leg. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Call resource. |
| `to` | string |  | The phone number, SIP address, Client identifier or SIM SID that received this call. Phone numbers are in [E.164](https://www.twilio.com/docs/glossary/what-e164) format (e.g., +16175551212). SIP addresses are formatted as `name@company.com`. Client identifiers are formatted `client:name`. SIM SIDs are formatted as `sim:sid`. |
| `to_formatted` | string |  | The phone number, SIP address or Client identifier that received this call. Formatted for display. Non-North American phone numbers are in [E.164](https://www.twilio.com/docs/glossary/what-e164) format (e.g., +442071838750). |
| `from` | string |  | The phone number, SIP address, Client identifier or SIM SID that made this call. Phone numbers are in [E.164](https://www.twilio.com/docs/glossary/what-e164) format (e.g., +16175551212). SIP addresses are formatted as `name@company.com`. Client identifiers are formatted `client:name`. SIM SIDs are formatted as `sim:sid`. |
| `from_formatted` | string |  | The calling phone number, SIP address, or Client identifier formatted for display. Non-North American phone numbers are in [E.164](https://www.twilio.com/docs/glossary/what-e164) format (e.g., +442071838750). |
| `phone_number_sid` | string |  | If the call was inbound, this is the SID of the IncomingPhoneNumber resource that received the call. If the call was outbound, it is the SID of the OutgoingCallerId resource from which the call was placed. |
| `status` | `call_enum_status` |  |  |
| `start_time` | string (date-time-rfc-2822) |  | The start time of the call, given as UTC in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. Empty if the call has not yet been dialed. |
| `end_time` | string (date-time-rfc-2822) |  | The time the call ended, given as UTC in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. Empty if the call did not complete successfully. |
| `duration` | string |  | The length of the call in seconds. This value is empty for busy, failed, unanswered, or ongoing calls. |
| `price` | string |  | The charge for this call, in the currency associated with the account. Populated after the call is completed. May not be immediately available. The price associated with a call only reflects the charge for connectivity. Charges for other call-related features such as Answering Machine Detection, Text-To-Speech, and SIP REFER are not included in this value. |
| `price_unit` | string (currency) |  | The currency in which `Price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g., `USD`, `EUR`, `JPY`). Always capitalized for calls. |
| `direction` | string |  | A string describing the direction of the call. Can be: `inbound` for inbound calls, `outbound-api` for calls initiated via the REST API or `outbound-dial` for calls initiated by a `<Dial>` verb. Using [Elastic SIP Trunking](https://www.twilio.com/docs/sip-trunking), the values can be [`trunking-terminating`](https://www.twilio.com/docs/sip-trunking#termination) for outgoing calls from your communications infrastructure to the PSTN or [`trunking-originating`](https://www.twilio.com/docs/sip-trunking#origination) for incoming calls to your communications infrastructure from the PSTN. |
| `answered_by` | string |  | Either `human` or `machine` if this call was initiated with answering machine detection. Empty otherwise. |
| `api_version` | string |  | The API version used to create the call. |
| `forwarded_from` | string |  | The forwarding phone number if this call was an incoming call forwarded from another number (depends on carrier supporting forwarding). Otherwise, empty. |
| `group_sid` | string |  | The Group SID associated with this call. If no Group is associated with the call, the field is empty. |
| `caller_name` | string |  | The caller's name if this call was an incoming call to a phone number with caller ID Lookup enabled. Otherwise, empty. |
| `queue_time` | string |  | The wait time in milliseconds before the call is placed. |
| `stir_verstat` | string |  | The STIR/SHAKEN verification status of the call, for example `TN-Validation-Passed-A`. Empty if the incoming call had no STIR/SHAKEN information. |
| `trunk_sid` | string |  | The unique identifier of the trunk resource that was used for this call. The field is empty if the call was not made using a SIP trunk or if the call is not terminated. |
| `uri` | string |  | The URI of this resource, relative to `https://api.twilio.com`. |
| `subresource_uris` | object (uri-map) |  | A list of subresources available to this call, identified by their URIs relative to `https://api.twilio.com`. |

## api.v2010.account.call.call_event

| Field | Type | Required | Description |
|---|---|---|---|
| `request` | object |  | Contains a dictionary representing the request of the call. |
| `response` | object |  | Contains a dictionary representing the call response, including a list of the call events. |

## api.v2010.account.call.call_notification

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Call Notification resource. |
| `api_version` | string |  | The API version used to create the Call Notification resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Call Notification resource is associated with. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `error_code` | string |  | A unique error code for the error condition that is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `log` | string |  | An integer log level that corresponds to the type of notification: `0` is ERROR, `1` is WARNING. |
| `message_date` | string (date-time-rfc-2822) |  | The date the notification was actually generated in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. Message buffering can cause this value to differ from `date_created`. |
| `message_text` | string |  | The text of the notification. |
| `more_info` | string (uri) |  | The URL for more information about the error condition. This value is a page in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `request_method` | string (http-method) enum: GET, POST |  | The HTTP method used to generate the notification. If the notification was generated during a phone call, this is the HTTP Method used to request the resource on your server. If the notification was generated by your use of our REST API, this is the HTTP method used to call the resource on our servers. |
| `request_url` | string (uri) |  | The URL of the resource that generated the notification. If the notification was generated during a phone call, this is the URL of the resource on your server that caused the notification. If the notification was generated by your use of our REST API, this is the URL of the resource you called. |
| `sid` | string |  | The unique string that that we created to identify the Call Notification resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.call.call_notification-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Call Notification resource. |
| `api_version` | string |  | The API version used to create the Call Notification resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Call Notification resource is associated with. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `error_code` | string |  | A unique error code for the error condition that is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `log` | string |  | An integer log level that corresponds to the type of notification: `0` is ERROR, `1` is WARNING. |
| `message_date` | string (date-time-rfc-2822) |  | The date the notification was actually generated in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. Message buffering can cause this value to differ from `date_created`. |
| `message_text` | string |  | The text of the notification. |
| `more_info` | string (uri) |  | The URL for more information about the error condition. This value is a page in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `request_method` | string (http-method) enum: GET, POST |  | The HTTP method used to generate the notification. If the notification was generated during a phone call, this is the HTTP Method used to request the resource on your server. If the notification was generated by your use of our REST API, this is the HTTP method used to call the resource on our servers. |
| `request_url` | string (uri) |  | The URL of the resource that generated the notification. If the notification was generated during a phone call, this is the URL of the resource on your server that caused the notification. If the notification was generated by your use of our REST API, this is the URL of the resource you called. |
| `request_variables` | string |  | The HTTP GET or POST variables we sent to your server. However, if the notification was generated by our REST API, this contains the HTTP POST or PUT variables you sent to our API. |
| `response_body` | string |  | The HTTP body returned by your server. |
| `response_headers` | string |  | The HTTP headers returned by your server. |
| `sid` | string |  | The unique string that that we created to identify the Call Notification resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.call.call_recording

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resource. |
| `api_version` | string |  | The API version used to make the recording. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Recording resource is associated with. |
| `conference_sid` | string |  | The Conference SID that identifies the conference associated with the recording, if a conference recording. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `start_time` | string (date-time-rfc-2822) |  | The start time of the recording in GMT and in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `duration` | string |  | The length of the recording in seconds. |
| `sid` | string |  | The unique string that that we created to identify the Recording resource. |
| `price` | number |  | The one-time cost of creating the recording in the `price_unit` currency. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `encryption_details` | object |  | How to decrypt the recording if it was encrypted using [Call Recording Encryption](https://www.twilio.com/docs/voice/tutorials/voice-recording-encryption) feature. |
| `price_unit` | string (currency) |  | The currency used in the `price` property. Example: `USD`. |
| `status` | `call_recording_enum_status` |  |  |
| `channels` | integer |  | The number of channels in the final recording file. Can be: `1`, or `2`. Separating a two leg call into two separate channels of the recording file is supported in [Dial](https://www.twilio.com/docs/voice/twiml/dial#attributes-record) and [Outbound Rest API](https://www.twilio.com/docs/voice/make-calls) record options. |
| `source` | `call_recording_enum_source` |  |  |
| `error_code` | integer |  | The error code that describes why the recording is `absent`. The error code is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). This value is null if the recording `status` is not `absent`. |
| `track` | string |  | The recorded track. Can be: `inbound`, `outbound`, or `both`. |

## api.v2010.account.call.payments

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Payments resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Payments resource is associated with. This will refer to the call sid that is producing the payment card (credit/ACH) information thru DTMF. |
| `sid` | string |  | The SID of the Payments resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.call.realtime_transcription

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the Transcription resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Transcription resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Transcription resource is associated with. |
| `name` | string |  | The user-specified name of this Transcription, if one was given when the Transcription was created. This may be used to stop the Transcription. |
| `status` | `realtime_transcription_enum_status` |  |  |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  |  |

## api.v2010.account.call.siprec

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the Siprec resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Siprec resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Siprec resource is associated with. |
| `name` | string |  | The user-specified name of this Siprec, if one was given when the Siprec was created. This may be used to stop the Siprec. |
| `status` | `siprec_enum_status` |  |  |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.call.stream

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The SID of the Stream resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Stream resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Stream resource is associated with. |
| `name` | string |  | The user-specified name of this Stream, if one was given when the Stream was created. This can be used to stop the Stream. |
| `status` | `stream_enum_status` |  |  |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.call.user_defined_message

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created User Defined Message. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the User Defined Message is associated with. |
| `sid` | string |  | The SID that uniquely identifies this User Defined Message. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this User Defined Message was created, given in RFC 2822 format. |

## api.v2010.account.call.user_defined_message_subscription

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that subscribed to the User Defined Messages. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the User Defined Message Subscription is associated with. This refers to the Call SID that is producing the User Defined Messages. |
| `sid` | string |  | The SID that uniquely identifies this User Defined Message Subscription. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this User Defined Message Subscription was created, given in RFC 2822 format. |
| `uri` | string |  | The URI of the User Defined Message Subscription Resource, relative to `https://api.twilio.com`. |

## api.v2010.account.conference

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Conference resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in UTC that this resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in UTC that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `api_version` | string |  | The API version used to create this conference. |
| `friendly_name` | string |  | A string that you assigned to describe this conference room. Maximum length is 128 characters. |
| `region` | string |  | A string that represents the Twilio Region where the conference audio was mixed. May be `us1`, `us2`, `ie1`, `de1`, `sg1`, `br1`, `au1`, and `jp1`. Basic conference audio will always be mixed in `us1`. Global Conference audio will be mixed nearest to the majority of participants. |
| `sid` | string |  | The unique, Twilio-provided string used to identify this Conference resource. |
| `status` | `conference_enum_status` |  |  |
| `uri` | string |  | The URI of this resource, relative to `https://api.twilio.com`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs relative to `https://api.twilio.com`. |
| `reason_conference_ended` | `conference_enum_reason_conference_ended` |  |  |
| `call_sid_ending_conference` | string |  | The call SID that caused the conference to end. |

## api.v2010.account.conference.conference_recording

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Conference Recording resource. |
| `api_version` | string |  | The API version used to create the recording. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Conference Recording resource is associated with. |
| `conference_sid` | string |  | The Conference SID that identifies the conference associated with the recording. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `start_time` | string (date-time-rfc-2822) |  | The start time of the recording in GMT and in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `duration` | string |  | The length of the recording in seconds. |
| `sid` | string |  | The unique string that that we created to identify the Conference Recording resource. |
| `price` | string |  | The one-time cost of creating the recording in the `price_unit` currency. |
| `price_unit` | string (currency) |  | The currency used in the `price` property. Example: `USD`. |
| `status` | `conference_recording_enum_status` |  |  |
| `channels` | integer |  | The number of channels in the final recording file. Can be: `1`, or `2`. Separating a two leg call into two separate channels of the recording file is supported in [Dial](https://www.twilio.com/docs/voice/twiml/dial#attributes-record) and [Outbound Rest API](https://www.twilio.com/docs/voice/make-calls) record options. |
| `source` | `conference_recording_enum_source` |  |  |
| `error_code` | integer |  | The error code that describes why the recording is `absent`. The error code is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). This value is null if the recording `status` is not `absent`. |
| `encryption_details` | object |  | How to decrypt the recording if it was encrypted using [Call Recording Encryption](https://www.twilio.com/docs/voice/tutorials/voice-recording-encryption) feature. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.conference.participant

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Participant resource. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Participant resource is associated with. |
| `label` | string |  | The user-specified label of this participant, if one was given when the participant was created. This may be used to fetch, update or delete the participant. |
| `call_sid_to_coach` | string |  | The SID of the participant who is being `coached`. The participant being coached is the only participant who can hear the participant who is `coaching`. |
| `coaching` | boolean |  | Whether the participant is coaching another call. Can be: `true` or `false`. If not present, defaults to `false` unless `call_sid_to_coach` is defined. If `true`, `call_sid_to_coach` must be defined. |
| `conference_sid` | string |  | The SID of the conference the participant is in. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `end_conference_on_exit` | boolean |  | Whether the conference ends when the participant leaves. Can be: `true` or `false` and the default is `false`. If `true`, the conference ends and all other participants drop out when the participant leaves. |
| `muted` | boolean |  | Whether the participant is muted. Can be `true` or `false`. |
| `hold` | boolean |  | Whether the participant is on hold. Can be `true` or `false`. |
| `start_conference_on_enter` | boolean |  | Whether the conference starts when the participant joins the conference, if it has not already started. Can be: `true` or `false` and the default is `true`. If `false` and the conference has not started, the participant is muted and hears background music until another participant starts the conference. |
| `status` | `participant_enum_status` |  |  |
| `queue_time` | string |  | The wait time in milliseconds before participant's call is placed. Only available in the response to a create participant request. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.connect_app

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the ConnectApp resource. |
| `authorize_redirect_url` | string (uri) |  | The URL we redirect the user to after we authenticate the user and obtain authorization to access the Connect App. |
| `company_name` | string |  | The company name set for the Connect App. |
| `deauthorize_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `deauthorize_callback_url`. |
| `deauthorize_callback_url` | string (uri) |  | The URL we call using the `deauthorize_callback_method` to de-authorize the Connect App. |
| `description` | string |  | The description of the Connect App. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `homepage_url` | string (uri) |  | The public URL where users can obtain more information about this Connect App. |
| `permissions` | array of `connect_app_enum_permission` |  | The set of permissions that your ConnectApp requests. |
| `sid` | string |  | The unique string that that we created to identify the ConnectApp resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.incoming_phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this IncomingPhoneNumber resource. |
| `address_sid` | string |  | The SID of the Address resource associated with the phone number. |
| `address_requirements` | `incoming_phone_number_enum_address_requirement` |  |  |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `identity_sid` | string |  | The SID of the Identity resource that we associate with the phone number. Some regions require an Identity to meet local regulations. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origin` | string |  | The phone number's origin. `twilio` identifies Twilio-owned phone numbers and `hosted` identifies hosted phone numbers. |
| `sid` | string |  | The unique string that that we created to identify this IncomingPhoneNumber resource. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_receive_mode` | `incoming_phone_number_enum_voice_receive_mode` |  |  |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database ($0.01 per look up). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call when the phone number receives a call. The `voice_url` will not be used if a `voice_application_sid` or a `trunk_sid` is set. |
| `emergency_status` | `incoming_phone_number_enum_emergency_status` |  |  |
| `emergency_address_sid` | string |  | The SID of the emergency address configuration that we use for emergency calling from this phone number. |
| `emergency_address_status` | `incoming_phone_number_enum_emergency_address_status` |  |  |
| `bundle_sid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |
| `status` | string |  |  |
| `type` | string |  | The phone number type. |

## api.v2010.account.incoming_phone_number.incoming_phone_number_assigned_add_on

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource. |
| `resource_sid` | string |  | The SID of the Phone Number to which the Add-on is assigned. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `description` | string |  | A short description of the functionality that the Add-on provides. |
| `configuration` | object |  | A JSON string that represents the current configuration of this Add-on installation. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their relative URIs. |

## api.v2010.account.incoming_phone_number.incoming_phone_number_assigned_add_on.incoming_phone_number_assigned_add_on_extension

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource. |
| `resource_sid` | string |  | The SID of the Phone Number to which the Add-on is assigned. |
| `assigned_add_on_sid` | string |  | The SID that uniquely identifies the assigned Add-on installation. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `product_name` | string |  | A string that you assigned to describe the Product this Extension is used within. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used in place of the resource's `sid` in the URL to address the resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `enabled` | boolean |  | Whether the Extension will be invoked. |

## api.v2010.account.incoming_phone_number.incoming_phone_number_local

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource. |
| `address_sid` | string |  | The SID of the Address resource associated with the phone number. |
| `address_requirements` | `incoming_phone_number_local_enum_address_requirement` |  |  |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `identity_sid` | string |  | The SID of the Identity resource that we associate with the phone number. Some regions require an Identity to meet local regulations. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origin` | string |  | The phone number's origin. `twilio` identifies Twilio-owned phone numbers and `hosted` identifies hosted phone numbers. |
| `sid` | string |  | The unique string that that we created to identify the resource. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_receive_mode` | `incoming_phone_number_local_enum_voice_receive_mode` |  |  |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database ($0.01 per look up). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call when this phone number receives a call. The `voice_url` will not be used if a `voice_application_sid` or a `trunk_sid` is set. |
| `emergency_status` | `incoming_phone_number_local_enum_emergency_status` |  |  |
| `emergency_address_sid` | string |  | The SID of the emergency address configuration that we use for emergency calling from this phone number. |
| `emergency_address_status` | `incoming_phone_number_local_enum_emergency_address_status` |  |  |
| `bundle_sid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |
| `status` | string |  |  |

## api.v2010.account.incoming_phone_number.incoming_phone_number_mobile

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource. |
| `address_sid` | string |  | The SID of the Address resource associated with the phone number. |
| `address_requirements` | `incoming_phone_number_mobile_enum_address_requirement` |  |  |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `identity_sid` | string |  | The SID of the Identity resource that we associate with the phone number. Some regions require an Identity to meet local regulations. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origin` | string |  | The phone number's origin. `twilio` identifies Twilio-owned phone numbers and `hosted` identifies hosted phone numbers. |
| `sid` | string |  | The unique string that that we created to identify the resource. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_receive_mode` | `incoming_phone_number_mobile_enum_voice_receive_mode` |  |  |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database ($0.01 per look up). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call when the phone number receives a call. The `voice_url` will not be used if a `voice_application_sid` or a `trunk_sid` is set. |
| `emergency_status` | `incoming_phone_number_mobile_enum_emergency_status` |  |  |
| `emergency_address_sid` | string |  | The SID of the emergency address configuration that we use for emergency calling from this phone number. |
| `emergency_address_status` | `incoming_phone_number_mobile_enum_emergency_address_status` |  |  |
| `bundle_sid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |
| `status` | string |  |  |

## api.v2010.account.incoming_phone_number.incoming_phone_number_toll_free

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the resource. |
| `address_sid` | string |  | The SID of the Address resource associated with the phone number. |
| `address_requirements` | `incoming_phone_number_toll_free_enum_address_requirement` |  |  |
| `api_version` | string |  | The API version used to start a new TwiML session. |
| `beta` | boolean |  | Whether the phone number is new to the Twilio platform. Can be: `true` or `false`. |
| `capabilities` | object (phone-number-capabilities) |  | The set of Boolean properties that indicate whether a phone number can receive calls or messages. Capabilities are `Voice`, `SMS`, and `MMS` and each capability can be: `true` or `false`. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `identity_sid` | string |  | The SID of the Identity resource that we associate with the phone number. Some regions require an Identity to meet local regulations. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origin` | string |  | The phone number's origin. `twilio` identifies Twilio-owned phone numbers and `hosted` identifies hosted phone numbers. |
| `sid` | string |  | The unique string that that we created to identify the resource. |
| `sms_application_sid` | string |  | The SID of the application that handles SMS messages sent to the phone number. If an `sms_application_sid` is present, we ignore all `sms_*_url` values and use those of the application. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when the phone number receives an incoming SMS message. |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `status_callback`. Can be: `GET` or `POST`. |
| `trunk_sid` | string |  | The SID of the Trunk that handles calls to the phone number. If a `trunk_sid` is present, we ignore all of the voice urls and voice applications and use those set on the Trunk. Setting a `trunk_sid` will automatically delete your `voice_application_sid` and vice versa. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_receive_mode` | `incoming_phone_number_toll_free_enum_voice_receive_mode` |  |  |
| `voice_application_sid` | string |  | The SID of the application that handles calls to the phone number. If a `voice_application_sid` is present, we ignore all of the voice urls and use those set on the application. Setting a `voice_application_sid` will automatically delete your `trunk_sid` and vice versa. |
| `voice_caller_id_lookup` | boolean |  | Whether we look up the caller's caller-ID name from the CNAM database ($0.01 per look up). Can be: `true` or `false`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs retrieving or executing the TwiML requested by `url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_url` | string (uri) |  | The URL we call when the phone number receives a call. The `voice_url` will not be used if a `voice_application_sid` or a `trunk_sid` is set. |
| `emergency_status` | `incoming_phone_number_toll_free_enum_emergency_status` |  |  |
| `emergency_address_sid` | string |  | The SID of the emergency address configuration that we use for emergency calling from this phone number. |
| `emergency_address_status` | `incoming_phone_number_toll_free_enum_emergency_address_status` |  |  |
| `bundle_sid` | string |  | The SID of the Bundle resource that you associate with the phone number. Some regions require a Bundle to meet local Regulations. |
| `status` | string |  |  |

## api.v2010.account.key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the Key resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |

## api.v2010.account.message

| Field | Type | Required | Description |
|---|---|---|---|
| `body` | string |  | The text content of the message |
| `num_segments` | string |  | The number of segments that make up the complete message. SMS message bodies that exceed the [character limit](https://www.twilio.com/docs/glossary/what-sms-character-limit) are segmented and charged as multiple messages. Note: For messages sent via a Messaging Service, `num_segments` is initially `0`, since a sender hasn't yet been assigned. |
| `direction` | `message_enum_direction` |  |  |
| `from` | string (phone-number) |  | The sender's phone number (in [E.164](https://en.wikipedia.org/wiki/E.164) format), [alphanumeric sender ID](https://www.twilio.com/docs/sms/quickstart), [Wireless SIM](https://www.twilio.com/docs/iot/wireless/programmable-wireless-send-machine-machine-sms-commands), [short code](https://www.twilio.com/en-us/messaging/channels/sms/short-codes), or [channel address](https://www.twilio.com/docs/messaging/channels) (e.g., `whatsapp:+15554449999`). For incoming messages, this is the number or channel address of the sender. For outgoing messages, this value is a Twilio phone number, alphanumeric sender ID, short code, or channel address from which the message is sent. |
| `to` | string |  | The recipient's phone number (in [E.164](https://en.wikipedia.org/wiki/E.164) format) or [channel address](https://www.twilio.com/docs/messaging/channels) (e.g. `whatsapp:+15552229999`) |
| `date_updated` | string (date-time-rfc-2822) |  | The [RFC 2822](https://datatracker.ietf.org/doc/html/rfc2822#section-3.3) timestamp (in GMT) of when the Message resource was last updated |
| `price` | string |  | The amount billed for the message in the currency specified by `price_unit`. The `price` is populated after the message has been sent/received, and may not be immediately availalble. View the [Pricing page](https://www.twilio.com/en-us/pricing) for more details. |
| `error_message` | string |  | The description of the `error_code` if the Message `status` is `failed` or `undelivered`. If no error was encountered, the value is `null`. The value returned in this field for a specific error cause is subject to change as Twilio improves errors. Users should not use the `error_code` and `error_message` fields programmatically. |
| `uri` | string |  | The URI of the Message resource, relative to `https://api.twilio.com`. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) associated with the Message resource |
| `num_media` | string |  | The number of media files associated with the Message resource. |
| `status` | `message_enum_status` |  |  |
| `messaging_service_sid` | string |  | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) associated with the Message resource. A unique default value is assigned if a Messaging Service is not used. |
| `sid` | string |  | The unique, Twilio-provided string that identifies the Message resource. |
| `date_sent` | string (date-time-rfc-2822) |  | The [RFC 2822](https://datatracker.ietf.org/doc/html/rfc2822#section-3.3) timestamp (in GMT) of when the Message was sent. For an outgoing message, this is when Twilio sent the message. For an incoming message, this is when Twilio sent the HTTP request to your incoming message webhook URL. |
| `date_created` | string (date-time-rfc-2822) |  | The [RFC 2822](https://datatracker.ietf.org/doc/html/rfc2822#section-3.3) timestamp (in GMT) of when the Message resource was created |
| `error_code` | integer |  | The [error code](https://www.twilio.com/docs/api/errors) returned if the Message `status` is `failed` or `undelivered`. If no error was encountered, the value is `null`. The value returned in this field for a specific error cause is subject to change as Twilio improves errors. Users should not use the `error_code` and `error_message` fields programmatically. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `api_version` | string |  | The API version used to process the Message |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs relative to `https://api.twilio.com` |

## api.v2010.account.message.media

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) associated with this Media resource. |
| `content_type` | string |  | The default [MIME type](https://en.wikipedia.org/wiki/Internet_media_type) of the media, for example `image/jpeg`, `image/png`, or `image/gif`. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT when this Media resource was created, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT when this Media resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `parent_sid` | string |  | The SID of the Message resource that is associated with this Media resource. |
| `sid` | string |  | The unique string that identifies this Media resource. |
| `uri` | string |  | The URI of this Media resource, relative to `https://api.twilio.com`. |

## api.v2010.account.message.message_feedback

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) associated with this MessageFeedback resource. |
| `message_sid` | string |  | The SID of the Message resource associated with this MessageFeedback resource. |
| `outcome` | `message_feedback_enum_outcome` |  |  |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT when this MessageFeedback resource was created, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT when this MessageFeedback resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.new_key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the NewKey resource. You will use this as the basic-auth `user` when authenticating to the API. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the API Key was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the new API Key was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `secret` | string |  | The secret your application uses to sign Access Tokens and to authenticate to the REST API (you will use this as the basic-auth `password`). **Note that for security reasons, this field is ONLY returned when the API Key is first created.** |

## api.v2010.account.new_signing_key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the NewSigningKey resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `secret` | string |  | The secret your application uses to sign Access Tokens and to authenticate to the REST API (you will use this as the basic-auth `password`). **Note that for security reasons, this field is ONLY returned when the API Key is first created.** |

## api.v2010.account.notification

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Notification resource. |
| `api_version` | string |  | The API version used to generate the notification. Can be empty for events that don't have a specific API version, such as incoming phone calls. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Notification resource is associated with. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `error_code` | string |  | A unique error code for the error condition that is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `log` | string |  | An integer log level that corresponds to the type of notification: `0` is ERROR, `1` is WARNING. |
| `message_date` | string (date-time-rfc-2822) |  | The date the notification was actually generated in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. Message buffering can cause this value to differ from `date_created`. |
| `message_text` | string |  | The text of the notification. |
| `more_info` | string (uri) |  | The URL for more information about the error condition. This value is a page in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `request_method` | string (http-method) enum: GET, POST |  | The HTTP method used to generate the notification. If the notification was generated during a phone call, this is the HTTP Method used to request the resource on your server. If the notification was generated by your use of our REST API, this is the HTTP method used to call the resource on our servers. |
| `request_url` | string (uri) |  | The URL of the resource that generated the notification. If the notification was generated during a phone call, this is the URL of the resource on your server that caused the notification. If the notification was generated by your use of our REST API, this is the URL of the resource you called. |
| `sid` | string |  | The unique string that that we created to identify the Notification resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.notification-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Notification resource. |
| `api_version` | string |  | The API version used to generate the notification. Can be empty for events that don't have a specific API version, such as incoming phone calls. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Notification resource is associated with. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `error_code` | string |  | A unique error code for the error condition that is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `log` | string |  | An integer log level that corresponds to the type of notification: `0` is ERROR, `1` is WARNING. |
| `message_date` | string (date-time-rfc-2822) |  | The date the notification was actually generated in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. Message buffering can cause this value to differ from `date_created`. |
| `message_text` | string |  | The text of the notification. |
| `more_info` | string (uri) |  | The URL for more information about the error condition. This value is a page in our [Error Dictionary](https://www.twilio.com/docs/api/errors). |
| `request_method` | string (http-method) enum: GET, POST |  | The HTTP method used to generate the notification. If the notification was generated during a phone call, this is the HTTP Method used to request the resource on your server. If the notification was generated by your use of our REST API, this is the HTTP method used to call the resource on our servers. |
| `request_url` | string (uri) |  | The URL of the resource that generated the notification. If the notification was generated during a phone call, this is the URL of the resource on your server that caused the notification. If the notification was generated by your use of our REST API, this is the URL of the resource you called. |
| `request_variables` | string |  | The HTTP GET or POST variables we sent to your server. However, if the notification was generated by our REST API, this contains the HTTP POST or PUT variables you sent to our API. |
| `response_body` | string |  | The HTTP body returned by your server. |
| `response_headers` | string |  | The HTTP headers returned by your server. |
| `sid` | string |  | The unique string that that we created to identify the Notification resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.outgoing_caller_id

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the OutgoingCallerId resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OutgoingCallerId resource. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.outgoing_caller_id.sms_verification

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string (phone-number) |  | The phone number being verified in [E.164](https://www.twilio.com/docs/glossary/what-e164) format. |
| `verification_sid` | string |  | The SID that uniquely identifies the verification. |
| `send_code_attempts` | array of object |  | An array of verification attempt objects containing the channel attempted and the channel-specific transaction SID. |

## api.v2010.account.outgoing_caller_id.verification_check

| Field | Type | Required | Description |
|---|---|---|---|
| `phone_number` | string (phone-number) |  | The phone number being verified in [E.164](https://www.twilio.com/docs/glossary/what-e164) format. |
| `verification_sid` | string |  | The SID that uniquely identifies the verification. |
| `status` | string |  | The status of the verification. Can be: `pending`, `approved`, or `failed`. |
| `caller_id_sid` | string |  | The SID of the OutgoingCallerId resource created when verification is approved. |

## api.v2010.account.queue

| Field | Type | Required | Description |
|---|---|---|---|
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `current_size` | integer |  | The number of calls currently in the queue. |
| `friendly_name` | string |  | A string that you assigned to describe this resource. |
| `uri` | string |  | The URI of this resource, relative to `https://api.twilio.com`. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this Queue resource. |
| `average_wait_time` | integer |  | The average wait time in seconds of the members in this queue. This is calculated at the time of the request. |
| `sid` | string |  | The unique string that that we created to identify this Queue resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `max_size` | integer |  | The maximum number of calls that can be in the queue. The default is 1000 and the maximum is 5000. |

## api.v2010.account.queue.member

| Field | Type | Required | Description |
|---|---|---|---|
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Member resource is associated with. |
| `date_enqueued` | string (date-time-rfc-2822) |  | The date that the member was enqueued, given in RFC 2822 format. |
| `position` | integer |  | This member's current position in the queue. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `wait_time` | integer |  | The number of seconds the member has been in the queue. |
| `queue_sid` | string |  | The SID of the Queue the member is in. |

## api.v2010.account.recording

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resource. |
| `api_version` | string |  | The API version used during the recording. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Recording resource is associated with. This will always refer to the parent leg of a two-leg call. |
| `conference_sid` | string |  | The Conference SID that identifies the conference associated with the recording, if a conference recording. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `start_time` | string (date-time-rfc-2822) |  | The start time of the recording in GMT and in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `duration` | string |  | The length of the recording in seconds. |
| `sid` | string |  | The unique string that that we created to identify the Recording resource. |
| `price` | string |  | The one-time cost of creating the recording in the `price_unit` currency. |
| `price_unit` | string |  | The currency used in the `price` property. Example: `USD`. |
| `status` | `recording_enum_status` |  |  |
| `channels` | integer |  | The number of channels in the recording resource. For information on specifying the number of channels in the downloaded recording file, check out [Fetch a Recording’s media file](https://www.twilio.com/docs/voice/api/recording#download-dual-channel-media-file). |
| `source` | `recording_enum_source` |  |  |
| `error_code` | integer |  | The error code that describes why the recording is `absent`. The error code is described in our [Error Dictionary](https://www.twilio.com/docs/api/errors). This value is null if the recording `status` is not `absent`. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `encryption_details` | object |  | How to decrypt the recording if it was encrypted using [Call Recording Encryption](https://www.twilio.com/docs/voice/tutorials/voice-recording-encryption) feature. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their relative URIs. |
| `media_url` | string (uri) |  | The URL of the media file associated with this recording resource. When stored externally, this is the full URL location of the media file. |

## api.v2010.account.recording.recording_add_on_result

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the Recording AddOnResult resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult resource. |
| `status` | `recording_add_on_result_enum_status` |  |  |
| `add_on_sid` | string |  | The SID of the Add-on to which the result belongs. |
| `add_on_configuration_sid` | string |  | The SID of the Add-on configuration. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_completed` | string (date-time-rfc-2822) |  | The date and time in GMT that the result was completed specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `reference_sid` | string |  | The SID of the recording to which the AddOnResult resource belongs. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their relative URIs. |

## api.v2010.account.recording.recording_add_on_result.recording_add_on_result_payload

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the Recording AddOnResult Payload resource. |
| `add_on_result_sid` | string |  | The SID of the AddOnResult to which the payload belongs. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult Payload resource. |
| `label` | string |  | The string provided by the vendor that describes the payload. |
| `add_on_sid` | string |  | The SID of the Add-on to which the result belongs. |
| `add_on_configuration_sid` | string |  | The SID of the Add-on configuration. |
| `content_type` | string |  | The MIME type of the payload. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `reference_sid` | string |  | The SID of the recording to which the AddOnResult resource that contains the payload belongs. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their relative URIs. |

## api.v2010.account.recording.recording_add_on_result.recording_add_on_result_payload.recording_add_on_result_payload_data

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  | The URL to redirect to to get the data returned by the AddOn that was previously stored. |

## api.v2010.account.recording.recording_transcription

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Transcription resource. |
| `api_version` | string |  | The API version used to create the transcription. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `duration` | string |  | The duration of the transcribed audio in seconds. |
| `price` | number |  | The charge for the transcript in the currency associated with the account. This value is populated after the transcript is complete so it may not be available immediately. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `recording_sid` | string |  | The SID of the [Recording](https://www.twilio.com/docs/voice/api/recording) from which the transcription was created. |
| `sid` | string |  | The unique string that that we created to identify the Transcription resource. |
| `status` | `recording_transcription_enum_status` |  |  |
| `transcription_text` | string |  | The text content of the transcription. |
| `type` | string |  | The transcription type. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.short_code

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created this ShortCode resource. |
| `api_version` | string |  | The API version used to start a new TwiML session when an SMS message is sent to this short code. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that this resource was last updated, specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | A string that you assigned to describe this resource. By default, the `FriendlyName` is the short code. |
| `short_code` | string |  | The short code. e.g., 894546. |
| `sid` | string |  | The unique string that that we created to identify this ShortCode resource. |
| `sms_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call the `sms_fallback_url`. Can be: `GET` or `POST`. |
| `sms_fallback_url` | string (uri) |  | The URL that we call if an error occurs while retrieving or executing the TwiML from `sms_url`. |
| `sms_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call the `sms_url`. Can be: `GET` or `POST`. |
| `sms_url` | string (uri) |  | The URL we call when receiving an incoming SMS message to this short code. |
| `uri` | string |  | The URI of this resource, relative to `https://api.twilio.com`. |

## api.v2010.account.signing_key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |
| `friendly_name` | string |  |  |
| `date_created` | string (date-time-rfc-2822) |  |  |
| `date_updated` | string (date-time-rfc-2822) |  |  |

## api.v2010.account.sip

Type: object

## api.v2010.account.sip.sip_credential_list

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) that owns this resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `friendly_name` | string |  | A human readable descriptive text that describes the CredentialList, up to 64 characters long. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `subresource_uris` | object (uri-map) |  | A list of credentials associated with this credential list. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com`. |

## api.v2010.account.sip.sip_credential_list.sip_credential

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique id of the Account that is responsible for this resource. |
| `credential_list_sid` | string |  | The unique id that identifies the credential list that includes this credential. |
| `username` | string |  | The username for this credential. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.sip.sip_domain

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SipDomain resource. |
| `api_version` | string |  | The API version used to process the call. |
| `auth_type` | string |  | The types of authentication you have mapped to your domain. Can be: `IP_ACL` and `CREDENTIAL_LIST`. If you have both defined for your domain, both will be returned in a comma delimited string. If `auth_type` is not defined, the domain will not be able to receive any traffic. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `domain_name` | string |  | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and "-" and must end with `sip.twilio.com`. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `sid` | string |  | The unique string that that we created to identify the SipDomain resource. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `voice_fallback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_fallback_url`. Can be: `GET` or `POST`. |
| `voice_fallback_url` | string (uri) |  | The URL that we call when an error occurs while retrieving or executing the TwiML requested from `voice_url`. |
| `voice_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_url`. Can be: `GET` or `POST`. |
| `voice_status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `voice_status_callback_url`. Either `GET` or `POST`. |
| `voice_status_callback_url` | string (uri) |  | The URL that we call to pass status parameters (such as call ended) to your application. |
| `voice_url` | string (uri) |  | The URL we call using the `voice_method` when the domain receives a call. |
| `subresource_uris` | object (uri-map) |  | A list of mapping resources associated with the SIP Domain resource identified by their relative URIs. |
| `sip_registration` | boolean |  | Whether to allow SIP Endpoints to register with the domain to receive calls. |
| `emergency_calling_enabled` | boolean |  | Whether emergency calling is enabled for the domain. If enabled, allows emergency calls on the domain from phone numbers with validated addresses. |
| `secure` | boolean |  | Whether secure SIP is enabled for the domain. If enabled, TLS will be enforced and SRTP will be negotiated on all incoming calls to this sip domain. |
| `byoc_trunk_sid` | string |  | The SID of the BYOC Trunk(Bring Your Own Carrier) resource that the Sip Domain will be associated with. |
| `emergency_caller_sid` | string |  | Whether an emergency caller sid is configured for the domain. If present, this phone number will be used as the callback for the emergency call. |

## api.v2010.account.sip.sip_domain.sip_auth

Type: object

## api.v2010.account.sip.sip_domain.sip_auth.sip_auth_calls

Type: object

## api.v2010.account.sip.sip_domain.sip_auth.sip_auth_calls.sip_auth_calls_credential_list_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialListMapping resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `sid` | string |  | The unique string that that we created to identify the CredentialListMapping resource. |

## api.v2010.account.sip.sip_domain.sip_auth.sip_auth_calls.sip_auth_calls_ip_access_control_list_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the IpAccessControlListMapping resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `sid` | string |  | The unique string that that we created to identify the IpAccessControlListMapping resource. |

## api.v2010.account.sip.sip_domain.sip_auth.sip_auth_registrations

Type: object

## api.v2010.account.sip.sip_domain.sip_auth.sip_auth_registrations.sip_auth_registrations_credential_list_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CredentialListMapping resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `sid` | string |  | The unique string that that we created to identify the CredentialListMapping resource. |

## api.v2010.account.sip.sip_domain.sip_credential_list_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique id of the Account that is responsible for this resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `domain_sid` | string |  | The unique string that is created to identify the SipDomain resource. |
| `friendly_name` | string |  | A human readable descriptive text for this resource, up to 64 characters long. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.sip.sip_domain.sip_ip_access_control_list_mapping

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique id of the Account that is responsible for this resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `domain_sid` | string |  | The unique string that is created to identify the SipDomain resource. |
| `friendly_name` | string |  | A human readable descriptive text for this resource, up to 64 characters long. |
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.sip.sip_ip_access_control_list

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique id of the [Account](https://www.twilio.com/docs/iam/api/account) that owns this resource. |
| `friendly_name` | string |  | A human readable descriptive text, up to 255 characters long. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `subresource_uris` | object (uri-map) |  | A list of the IpAddress resources associated with this IP access control list resource. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.sip.sip_ip_access_control_list.sip_ip_address

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | A 34 character string that uniquely identifies this resource. |
| `account_sid` | string |  | The unique id of the Account that is responsible for this resource. |
| `friendly_name` | string |  | A human readable descriptive text for this resource, up to 255 characters long. |
| `ip_address` | string |  | An IP address in dotted decimal notation from which you want to accept traffic. Any SIP requests from this IP address will be allowed by Twilio. IPv4 only supported today. |
| `cidr_prefix_length` | integer |  | An integer representing the length of the CIDR prefix to use with this IP address when accepting traffic. By default the entire IP address is used. |
| `ip_access_control_list_sid` | string |  | The unique id of the IpAccessControlList resource that includes this resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date that this resource was created, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date that this resource was last updated, given as GMT in [RFC 2822](https://www.php.net/manual/en/class.datetime.php#datetime.constants.rfc2822) format. |
| `uri` | string |  | The URI for this resource, relative to `https://api.twilio.com` |

## api.v2010.account.token

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Token resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `ice_servers` | array of object (ice-server) |  | An array representing the ephemeral credentials and the STUN and TURN server URIs. |
| `password` | string |  | The temporary password that the username will use when authenticating with Twilio. |
| `ttl` | string |  | The duration in seconds for which the username and password are valid. |
| `username` | string |  | The temporary username that uniquely identifies a Token. |

## api.v2010.account.transcription

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Transcription resource. |
| `api_version` | string |  | The API version used to create the transcription. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `duration` | string |  | The duration of the transcribed audio in seconds. |
| `price` | number |  | The charge for the transcript in the currency associated with the account. This value is populated after the transcript is complete so it may not be available immediately. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `recording_sid` | string |  | The SID of the [Recording](https://www.twilio.com/docs/voice/api/recording) from which the transcription was created. |
| `sid` | string |  | The unique string that that we created to identify the Transcription resource. |
| `status` | `transcription_enum_status` |  |  |
| `transcription_text` | string |  | The text content of the transcription. |
| `type` | string |  | The transcription type. Can only be: `fast`. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |

## api.v2010.account.usage

Type: object

## api.v2010.account.usage.usage_record

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_all_time

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_daily

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_last_month

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_monthly

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_this_month

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_today

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_yearly

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_record.usage_record_yesterday

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that accrued the usage. |
| `api_version` | string |  | The API version used to create the resource. |
| `as_of` | string |  | Usage records up to date as of this timestamp, formatted as YYYY-MM-DDTHH:MM:SS+00:00. All timestamps are in GMT |
| `category` | string |  | The category of usage. For more information, see [Usage Categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `count` | string |  | The number of usage events, such as the number of calls. |
| `count_unit` | string |  | The units in which `count` is measured, such as `calls` for calls or `messages` for SMS. |
| `description` | string |  | A plain-language description of the usage category. |
| `end_date` | string (date) |  | The last date for which usage is included in the UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `price` | number |  | The total price of the usage in the currency specified in `price_unit` and associated with the account. |
| `price_unit` | string (currency) |  | The currency in which `price` is measured, in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format, such as `usd`, `eur`, and `jpy`. |
| `start_date` | string (date) |  | The first date for which usage is included in this UsageRecord. The date is specified in GMT and formatted as `YYYY-MM-DD`. |
| `subresource_uris` | object (uri-map) |  | A list of related resources identified by their URIs. For more information, see [List Subresources](https://www.twilio.com/docs/usage/api/usage-record#list-subresources). |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage` | string |  | The amount used to bill usage and measured in units described in `usage_unit`. |
| `usage_unit` | string |  | The units in which `usage` is measured, such as `minutes` for calls or `messages` for SMS. |

## api.v2010.account.usage.usage_trigger

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the trigger monitors. |
| `api_version` | string |  | The API version used to create the resource. |
| `callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we use to call `callback_url`. Can be: `GET` or `POST`. |
| `callback_url` | string (uri) |  | The URL we call using the `callback_method` when the trigger fires. |
| `current_value` | string |  | The current value of the field the trigger is watching. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_fired` | string (date-time-rfc-2822) |  | The date and time in GMT that the trigger was last fired specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the trigger. |
| `recurring` | `usage_trigger_enum_recurring` |  |  |
| `sid` | string |  | The unique string that that we created to identify the UsageTrigger resource. |
| `trigger_by` | `usage_trigger_enum_trigger_field` |  |  |
| `trigger_value` | string |  | The value at which the trigger will fire. Must be a positive, numeric value. |
| `uri` | string |  | The URI of the resource, relative to `https://api.twilio.com`. |
| `usage_category` | string |  | The usage category the trigger watches. Must be one of the supported [usage categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `usage_record_uri` | string |  | The URI of the [UsageRecord](https://www.twilio.com/docs/usage/api/usage-record) resource this trigger watches, relative to `https://api.twilio.com`. |

## api.v2010.account.validation_request

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for the Caller ID. |
| `call_sid` | string |  | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the Caller ID is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `phone_number` | string (phone-number) |  | The phone number to verify in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `validation_code` | string |  | The 6 digit validation code that someone must enter to validate the Caller ID when `phone_number` is called. |

## authorized_connect_app_enum_permission

The set of permissions that you authorized for the Connect App.  Can be: `get-all` or `post-all`.

Type: string enum: get-all, post-all

## call_enum_event

Type: string enum: initiated, ringing, answered, completed

## call_enum_status

The status of this call. Can be: `queued`, `ringing`, `in-progress`, `canceled`, `completed`, `failed`, `busy` or `no-answer`. See [Call Status Values](https://www.twilio.com/docs/voice/api/call-resource#call-status-values) below for more information.

Type: string enum: queued, ringing, in-progress, completed, busy, failed, no-answer, canceled

## call_enum_update_status

Type: string enum: canceled, completed

## call_recording_enum_source

How the recording was created. Can be: `DialVerb`, `Conference`, `OutboundAPI`, `Trunking`, `RecordVerb`, `StartCallRecordingAPI`, and `StartConferenceRecordingAPI`.

Type: string enum: DialVerb, Conference, OutboundAPI, Trunking, RecordVerb, StartCallRecordingAPI, StartConferenceRecordingAPI

## call_recording_enum_status

The status of the recording. Can be: `processing`, `completed` and `absent`. For more detailed statuses on in-progress recordings, check out how to [Update a Recording Resource](https://www.twilio.com/docs/voice/api/recording#update-a-recording-resource).

Type: string enum: in-progress, paused, stopped, processing, completed, absent

## conference_enum_reason_conference_ended

The reason why a conference ended. When a conference is in progress, will be `null`. When conference is completed, can be: `conference-ended-via-api`, `participant-with-end-conference-on-exit-left`, `participant-with-end-conference-on-exit-kicked`, `last-participant-kicked`, or `last-participant-left`.

Type: string enum: conference-ended-via-api, participant-with-end-conference-on-exit-left, participant-with-end-conference-on-exit-kicked, last-participant-kicked, last-participant-left

## conference_enum_status

The status of this conference. Can be: `init`, `in-progress`, or `completed`.

Type: string enum: init, in-progress, completed

## conference_enum_update_status

Type: string enum: completed

## conference_recording_enum_source

How the recording was created. Can be: `DialVerb`, `Conference`, `OutboundAPI`, `Trunking`, `RecordVerb`, `StartCallRecordingAPI`, `StartConferenceRecordingAPI`.

Type: string enum: DialVerb, Conference, OutboundAPI, Trunking, RecordVerb, StartCallRecordingAPI, StartConferenceRecordingAPI

## conference_recording_enum_status

The status of the recording. Can be: `processing`, `completed` and `absent`. For more detailed statuses on in-progress recordings, check out how to [Update a Recording Resource](https://www.twilio.com/docs/voice/api/recording#update-a-recording-resource).

Type: string enum: in-progress, paused, stopped, processing, completed, absent

## connect_app_enum_permission

The set of permissions that your ConnectApp requests.

Type: string enum: get-all, post-all

## dependent_phone_number_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## dependent_phone_number_enum_emergency_status

Whether the phone number is enabled for emergency calling.

Type: string enum: Active, Inactive

## incoming_phone_number_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## incoming_phone_number_enum_emergency_address_status

The status of address registration with emergency services. A registered emergency address will be used during handling of emergency calls from this number.

Type: string enum: registered, unregistered, pending-registration, registration-failure, pending-unregistration, unregistration-failure

## incoming_phone_number_enum_emergency_status

The parameter displays if emergency calling is enabled for this number. Active numbers may place emergency calls by dialing valid emergency numbers for the country.

Type: string enum: Active, Inactive

## incoming_phone_number_enum_voice_receive_mode

Type: string enum: voice, fax

## incoming_phone_number_local_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## incoming_phone_number_local_enum_emergency_address_status

The status of address registration with emergency services. A registered emergency address will be used during handling of emergency calls from this number.

Type: string enum: registered, unregistered, pending-registration, registration-failure, pending-unregistration, unregistration-failure

## incoming_phone_number_local_enum_emergency_status

The parameter displays if emergency calling is enabled for this number. Active numbers may place emergency calls by dialing valid emergency numbers for the country.

Type: string enum: Active, Inactive

## incoming_phone_number_local_enum_voice_receive_mode

Type: string enum: voice, fax

## incoming_phone_number_mobile_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## incoming_phone_number_mobile_enum_emergency_address_status

The status of address registration with emergency services. A registered emergency address will be used during handling of emergency calls from this number.

Type: string enum: registered, unregistered, pending-registration, registration-failure, pending-unregistration, unregistration-failure

## incoming_phone_number_mobile_enum_emergency_status

The parameter displays if emergency calling is enabled for this number. Active numbers may place emergency calls by dialing valid emergency numbers for the country.

Type: string enum: Active, Inactive

## incoming_phone_number_mobile_enum_voice_receive_mode

Type: string enum: voice, fax

## incoming_phone_number_toll_free_enum_address_requirement

Whether the phone number requires an [Address](https://www.twilio.com/docs/usage/api/address) registered with Twilio. Can be: `none`, `any`, `local`, or `foreign`.

Type: string enum: none, any, local, foreign

## incoming_phone_number_toll_free_enum_emergency_address_status

The status of address registration with emergency services. A registered emergency address will be used during handling of emergency calls from this number.

Type: string enum: registered, unregistered, pending-registration, registration-failure, pending-unregistration, unregistration-failure

## incoming_phone_number_toll_free_enum_emergency_status

The parameter displays if emergency calling is enabled for this number. Active numbers may place emergency calls by dialing valid emergency numbers for the country.

Type: string enum: Active, Inactive

## incoming_phone_number_toll_free_enum_voice_receive_mode

Type: string enum: voice, fax

## message_enum_address_retention

Determines if the address can be stored or obfuscated based on privacy settings

Type: string enum: retain, obfuscate

## message_enum_content_retention

Determines if the message content can be stored or redacted based on privacy settings

Type: string enum: retain, discard

## message_enum_direction

The direction of the message. Can be: `inbound` for incoming messages, `outbound-api` for messages created by the REST API, `outbound-call` for messages created during a call, or `outbound-reply` for messages created in response to an incoming message.

Type: string enum: inbound, outbound-api, outbound-call, outbound-reply

## message_enum_risk_check

Include this parameter with a value of `disable` to skip any kind of risk check on the respective message request.

Type: string enum: enable, disable

## message_enum_schedule_type

For Messaging Services only: Include this parameter with a value of `fixed` in conjuction with the `send_time` parameter in order to [schedule a Message](https://www.twilio.com/docs/messaging/features/message-scheduling).

Type: string enum: fixed

## message_enum_status

The status of the Message. Possible values: `accepted`, `scheduled`, `canceled`, `queued`, `sending`, `sent`, `failed`, `delivered`, `undelivered`, `receiving`, `received`, or `read` (WhatsApp only). For more information, See [detailed descriptions](https://www.twilio.com/docs/sms/api/message-resource#message-status-values).

Type: string enum: queued, sending, sent, failed, delivered, undelivered, receiving, received, accepted, scheduled, read, partially_delivered

## message_enum_traffic_type

Type: string enum: free

## message_enum_update_status

Type: string enum: canceled

## message_feedback_enum_outcome

Reported outcome indicating whether there is confirmation that the Message recipient performed a tracked user action. Can be: `unconfirmed` or `confirmed`. For more details see [How to Optimize Message Deliverability with Message Feedback](https://www.twilio.com/docs/messaging/guides/send-message-feedback-to-twilio).

Type: string enum: confirmed, unconfirmed

## participant_enum_status

The status of the participant's call in a session. Can be: `queued`, `connecting`, `ringing`, `connected`, `complete`, or `failed`.

Type: string enum: queued, connecting, ringing, connected, complete, failed

## payments_enum_bank_account_type

Type of bank account if payment source is ACH. One of `consumer-checking`, `consumer-savings`, or `commercial-checking`. The default value is `consumer-checking`.

Type: string enum: consumer-checking, consumer-savings, commercial-checking

## payments_enum_capture

The piece of payment information that you wish the caller to enter. Must be one of `payment-card-number`, `expiration-date`, `security-code`, `postal-code`, `bank-routing-number`, `bank-account-number`, or their `-matcher` variants for input confirmation when `RequireMatchingInputs` is enabled.

Type: string enum: payment-card-number, expiration-date, security-code, postal-code, bank-routing-number, bank-account-number, payment-card-number-matcher, expiration-date-matcher, security-code-matcher, postal-code-matcher

## payments_enum_payment_method

Type of payment being captured. One of `credit-card` or `ach-debit`. The default value is `credit-card`.

Type: string enum: credit-card, ach-debit

## payments_enum_status

Indicates whether the current payment session should be cancelled or completed. When `cancel` the payment session is cancelled. When `complete`, Twilio sends the payment information to the selected Pay Connector for processing.

Type: string enum: complete, cancel

## payments_enum_token_type

Indicates whether the payment method should be tokenized as a `one-time`, `reusable`, or `payment-method` token. The default value is `reusable`. Do not enter a charge amount when tokenizing. If a charge amount is entered, the payment method will be charged and not tokenized.

Type: string enum: one-time, reusable, payment-method

## realtime_transcription_enum_status

The status - one of `stopped`, `in-flight`

Type: string enum: in-progress, stopped

## realtime_transcription_enum_track

One of `inbound_track`, `outbound_track`, `both_tracks`.

Type: string enum: inbound_track, outbound_track, both_tracks

## realtime_transcription_enum_update_status

Type: string enum: stopped

## recording_add_on_result_enum_status

The status of the result. Can be: `canceled`, `completed`, `deleted`, `failed`, `in-progress`, `init`, `processing`, `queued`.

Type: string enum: canceled, completed, deleted, failed, in-progress, init, processing, queued

## recording_enum_source

How the recording was created. Can be: `DialVerb`, `Conference`, `OutboundAPI`, `Trunking`, `RecordVerb`, `StartCallRecordingAPI`, and `StartConferenceRecordingAPI`.

Type: string enum: DialVerb, Conference, OutboundAPI, Trunking, RecordVerb, StartCallRecordingAPI, StartConferenceRecordingAPI

## recording_enum_status

The status of the recording. Can be: `processing`, `completed`, `absent` or `deleted`. For information about more detailed statuses on in-progress recordings, check out how to [Update a Recording Resource](https://www.twilio.com/docs/voice/api/recording#update-a-recording-resource).

Type: string enum: in-progress, paused, stopped, processing, completed, absent, deleted

## recording_transcription_enum_status

The status of the transcription. Can be: `in-progress`, `completed`, `failed`.

Type: string enum: in-progress, completed, failed

## siprec_enum_status

The status - one of `stopped`, `in-progress`

Type: string enum: in-progress, stopped

## siprec_enum_track

One of `inbound_track`, `outbound_track`, `both_tracks`.

Type: string enum: inbound_track, outbound_track, both_tracks

## siprec_enum_update_status

Type: string enum: stopped

## sms_feedback_enum_outcome

Type: string enum: confirmed, unconfirmed, received, not-received, delayed

## sms_message_enum_direction

Type: string enum: inbound, outbound-api, outbound-call, outbound-reply

## sms_message_enum_status

Type: string enum: queued, sending, sent, failed, delivered, undelivered, receiving, received, accepted, scheduled, read, partially_delivered

## sms_message_enum_update_status

Type: string enum: canceled

## stream_enum_status

The status of the Stream. Possible values are `stopped` and `in-progress`.

Type: string enum: in-progress, stopped

## stream_enum_track

The tracks to be included in the Stream. Possible values are `inbound_track`, `outbound_track`, `both_tracks`. Default value is `inbound_track`.

Type: string enum: inbound_track, outbound_track, both_tracks

## stream_enum_update_status

Type: string enum: stopped

## transcription_enum_status

The status of the transcription. Can be: `in-progress`, `completed`, `failed`.

Type: string enum: in-progress, completed, failed

## usage_trigger_enum_recurring

The frequency of a recurring UsageTrigger.  Can be: `daily`, `monthly`, or `yearly` for recurring triggers or empty for non-recurring triggers. A trigger will only fire once during each period. Recurring times are in GMT.

Type: string enum: daily, monthly, yearly, alltime

## usage_trigger_enum_trigger_field

The field in the [UsageRecord](https://www.twilio.com/docs/usage/api/usage-record) resource that fires the trigger.  Can be: `count`, `usage`, or `price`, as described in the [UsageRecords documentation](https://www.twilio.com/docs/usage/api/usage-record#usage-count-price).

Type: string enum: count, usage, price

