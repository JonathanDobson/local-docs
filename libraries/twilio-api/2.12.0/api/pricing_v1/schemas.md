# Twilio - Pricing 1.0.0 — schemas

## pricing.v1.messaging

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## pricing.v1.messaging.messaging_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.messaging.messaging_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `outbound_sms_prices` | array of object (outbound-sms-price) |  | The list of [OutboundSMSPrice](https://www.twilio.com/docs/sms/api/pricing#outbound-sms-price) records that represent the price to send a message for each MCC/MNC applicable in this country. |
| `inbound_sms_prices` | array of object (inbound-sms-price) |  | The list of [InboundPrice](https://www.twilio.com/docs/sms/api/pricing#inbound-price) records that describe the price to receive an inbound SMS to the different Twilio phone number types supported in this country |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](http://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## pricing.v1.phone_number.phone_number_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.phone_number.phone_number_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `phone_number_prices` | array of object (phone-number-price) |  | The list of [PhoneNumberPrice](https://www.twilio.com/docs/phone-numbers/pricing#phone-number-price) records. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](http://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.voice

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  |  |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## pricing.v1.voice.voice_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.voice.voice_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `outbound_prefix_prices` | array of object (outbound-prefix-price) |  | The list of OutboundPrefixPrice records, which include a list of the `prefixes`, the `friendly_name`, `base_price`, and the `current_price` for those prefixes. |
| `inbound_call_prices` | array of object (inbound-call-price) |  | The list of [InboundCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) records. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](http://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v1.voice.voice_number

| Field | Type | Required | Description |
|---|---|---|---|
| `number` | string (phone-number) |  | The phone number. |
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `outbound_call_price` | object (outbound-call-price) |  | The OutboundCallPrice record, which includes a list of `origination_prefixes` and the `base_price` and `current_price` for those prefixes. |
| `inbound_call_price` | object (inbound-call-price) |  | The [InboundCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) record. If `null`, the Phone Number is not a Twilio number owned by this account. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](http://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

