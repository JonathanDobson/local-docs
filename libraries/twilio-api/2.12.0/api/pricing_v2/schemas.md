# Twilio - Pricing 1.0.0 — schemas

## pricing.v2.trunking_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v2.trunking_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `terminating_prefix_prices` | array of object (outbound-prefix-price-with-origin) |  | The list of [TerminatingPrefixPrice](https://www.twilio.com/docs/voice/pricing#outbound-prefix-price-with-origin) records. |
| `originating_call_prices` | array of object (inbound-call-price) |  | The list of [OriginatingCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) records. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v2.trunking_number

| Field | Type | Required | Description |
|---|---|---|---|
| `destination_number` | string (phone-number) |  | The destination phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origination_number` | string (phone-number) |  | The origination phone number in [[E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) |
| `terminating_prefix_prices` | array of object (outbound-prefix-price-with-origin) |  |  |
| `originating_call_price` | object (inbound-call-price) |  | The [OriginatingCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) record. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v2.voice

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The resource name. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of the related Countries and Numbers resources. |

## pricing.v2.voice.voice_country

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v2.voice.voice_country-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `outbound_prefix_prices` | array of object (outbound-prefix-price-with-origin) |  | The list of [OutboundPrefixPriceWithOrigin](https://www.twilio.com/docs/voice/pricing#outbound-prefix-price-with-origin) records. |
| `inbound_call_prices` | array of object (inbound-call-price) |  | The list of [InboundCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) records. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## pricing.v2.voice.voice_number

| Field | Type | Required | Description |
|---|---|---|---|
| `destination_number` | string (phone-number) |  | The destination phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `origination_number` | string (phone-number) |  | The origination phone number in [[E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `country` | string |  | The name of the country. |
| `iso_country` | string (iso-country-code) |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) |
| `outbound_call_prices` | array of object (outbound-call-price-with-origin) |  | The list of [OutboundCallPriceWithOrigin](https://www.twilio.com/docs/voice/pricing#outbound-call-price-with-origin) records. |
| `inbound_call_price` | object (inbound-call-price) |  | The [InboundCallPrice](https://www.twilio.com/docs/voice/pricing#inbound-call-price) record. |
| `price_unit` | string (currency) |  | The currency in which prices are measured, specified in [ISO 4127](https://www.iso.org/iso/home/standards/currency_codes.htm) format (e.g. `usd`, `eur`, `jpy`). |
| `url` | string (uri) |  | The absolute URL of the resource. |

