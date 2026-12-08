# Twilio - Messaging 1.0.0 — MessagingV3WhatsappMessageCostEstimate

## GET /v3/MessageCostEstimate

operationId: `FetchV3WhatsappMessageCostEstimate`

Fetch a WhatsApp message cost estimate

Fetch the estimated cost and delivery ranges for WhatsApp Marketing Max Pricing messages sent to a single country, at multiple max price (bid) amounts. This applies to Marketing Max Pricing messages only. Estimates are generated from historical data over the requested lookback window and are informational only.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `country` | query | string | yes | The ISO-3166-1 alpha-2 country code to estimate for. Exactly one country is accepted. |
| `lookbackWindow` | query | string enum: L1D, L7D, L14D, L28D | yes | The historical lookback window used to compute the estimate. |

| Response | Description | Body |
|---|---|---|
| 200 | Message cost estimate was successfully computed. | `MessageCostEstimateResponse` |
| 400 | Invalid request. The country or lookbackWindow is missing or malformed, more than one country was supplied, or the country is not eligible for cost estimation. | object |
| 401 | Authentication credentials are missing or invalid. | object |
| 404 | No WhatsApp Business Account is configured for the account. | object |
| 503 | The service is unavailable, the request timed out, or the WhatsApp API returned an error. The request should be retried. | object |
