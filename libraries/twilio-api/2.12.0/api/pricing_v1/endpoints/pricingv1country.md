# Twilio - Pricing 1.0.0 — PricingV1Country

## GET /v1/Messaging/Countries

operationId: `ListMessagingCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Messaging/Countries/{IsoCountry}

operationId: `FetchMessagingCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | path | string (iso-country-code) | yes | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the pricing information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v1.messaging.messaging_country-instance` |

## GET /v1/PhoneNumbers/Countries

operationId: `ListPhoneNumberCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/PhoneNumbers/Countries/{IsoCountry}

operationId: `FetchPhoneNumberCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | path | string (iso-country-code) | yes | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the pricing information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v1.phone_number.phone_number_country-instance` |

## GET /v1/Voice/Countries

operationId: `ListVoiceCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Voice/Countries/{IsoCountry}

operationId: `FetchVoiceCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | path | string (iso-country-code) | yes | The [ISO country code](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the pricing information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v1.voice.voice_country-instance` |
