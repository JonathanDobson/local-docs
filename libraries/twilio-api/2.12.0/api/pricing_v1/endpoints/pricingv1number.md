# Twilio - Pricing 1.0.0 — PricingV1Number

## GET /v1/Voice/Numbers/{Number}

operationId: `FetchVoiceNumber`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Number` | path | string (phone-number) | yes | The phone number to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `pricing.v1.voice.voice_number` |
