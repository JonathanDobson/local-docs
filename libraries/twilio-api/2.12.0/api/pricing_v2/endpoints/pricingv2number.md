# Twilio - Pricing 1.0.0 — PricingV2Number

## GET /v2/Trunking/Numbers/{DestinationNumber}

operationId: `FetchTrunkingNumber`

Fetch pricing information for a specific destination and, optionally, origination phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DestinationNumber` | path | string (phone-number) | yes | The destination phone number, in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, for which to fetch the origin-based voice pricing information. E.164 format consists of a + followed by the country code and subscriber number. |
| `OriginationNumber` | query | string (phone-number) |  | The origination phone number, in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, for which to fetch the origin-based voice pricing information. E.164 format consists of a + followed by the country code and subscriber number. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v2.trunking_number` |

## GET /v2/Voice/Numbers/{DestinationNumber}

operationId: `FetchVoiceNumber`

Fetch pricing information for a specific destination and, optionally, origination phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DestinationNumber` | path | string (phone-number) | yes | The destination phone number, in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, for which to fetch the origin-based voice pricing information. E.164 format consists of a + followed by the country code and subscriber number. |
| `OriginationNumber` | query | string (phone-number) |  | The origination phone number, in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, for which to fetch the origin-based voice pricing information. E.164 format consists of a + followed by the country code and subscriber number. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v2.voice.voice_number` |
