# Twilio - Messaging 1.0.0 — schemas

## AppleTypingIndicatorRequest

Typing indicator request for Apple Messages for Business channel.

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | string enum: APPLE | yes | The messaging channel. Must be "APPLE". |
| `from` | string | yes | The Apple Messages for Business identifier of the sender (business). |
| `to` | string | yes | The Apple Messages for Business identifier of the recipient (customer). |
| `event` | string enum: START, END |  | The type of typing event. "START" indicates the agent began typing, "END" indicates the agent stopped typing. Defaults to "START". |

## MessageCostEstimateBidLevel

A single bid-level row in the message cost estimate.

| Field | Type | Required | Description |
|---|---|---|---|
| `bidAmount` | integer (int64) |  | Max price per 1,000 message deliveries, in the smallest unit of `currency`. |
| `targetedUsers` | integer (int64) |  | The normalized user base the estimate is scaled to (fixed at 1,000 during beta). |
| `estimatedDeliveries` | `MessageCostEstimateRange` |  |  |
| `estimatedCost` | `MessageCostEstimateRange` |  |  |

## MessageCostEstimateRange

A lower/upper bound pair. For `estimatedCost`, the estimated average cost per 1,000 deliveries in the currency's smallest unit; for `estimatedDeliveries`, whole counts.

| Field | Type | Required | Description |
|---|---|---|---|
| `lower` | number |  |  |
| `upper` | number |  |  |

## MessageCostEstimateResponse

Estimated cost and delivery ranges at a series of bid levels.

| Field | Type | Required | Description |
|---|---|---|---|
| `currency` | string |  | The WhatsApp Business Account's currency (e.g. `USD`). `bidAmount` and cost bounds are in this currency's smallest unit. |
| `country` | string |  | The ISO-3166-1 alpha-2 country code the estimate was computed for. |
| `lookbackWindow` | string enum: L1D, L7D, L14D, L28D |  | The historical lookback window used to compute the estimate. |
| `estimates` | array of `MessageCostEstimateBidLevel` |  | One entry per bid level. |
| `disclaimer` | string |  | Estimates are historical and informational only; actual delivery and cost may vary. |

## RcsTypingIndicatorRequest

Typing indicator request for RCS channel.

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | string enum: RCS | yes | The messaging channel. Must be "RCS". |
| `from` | string | yes | The RCS agent identifier of the sender (business). |
| `to` | string | yes | The RCS recipient identifier in E.164 format prefixed with "rcs:". |
| `event` | string enum: START |  | The type of typing event. Currently only "START" is supported for RCS, indicating the agent began typing. Defaults to "START". |

## TypingIndicatorRequest

Request body for sending a typing indicator. The schema varies by channel. Use the `channel` field to determine which properties are required.

Type: oneOf(`WhatsAppTypingIndicatorRequest`, `AppleTypingIndicatorRequest`, `RcsTypingIndicatorRequest`)

## WhatsAppTypingIndicatorRequest

Typing indicator request for WhatsApp channel. Requires a messageId from a recent inbound message.

| Field | Type | Required | Description |
|---|---|---|---|
| `channel` | string enum: WHATSAPP | yes | The messaging channel. Must be "WHATSAPP". |
| `messageId` | string | yes | The SID of a recent inbound message from the recipient. Must be an SM or MM SID format. |

