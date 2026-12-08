# Twilio - Pricing 1.0.0 — PricingV2Country

## GET /v2/Trunking/Countries

operationId: `ListTrunkingCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Trunking/Countries/{IsoCountry}

operationId: `FetchTrunkingCountry`

Fetch a specific Country.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | path | string (iso-country-code) | yes | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the origin-based voice pricing information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v2.trunking_country-instance` |

## GET /v2/Voice/Countries

operationId: `ListVoiceCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Voice/Countries/{IsoCountry}

operationId: `FetchVoiceCountry`

Fetch a specific Country.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCountry` | path | string (iso-country-code) | yes | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the origin-based voice pricing information to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v2.voice.voice_country-instance` |
