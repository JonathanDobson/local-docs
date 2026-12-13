# Twilio - Accounts 1.0.0 — AccountsV1MessagingSmsPumpingProtection

## GET /v1/Messaging/SmsPumpingProtection

operationId: `FetchMessagingSmsPumpingProtection`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.messaging_sms_pumping_protection` |

## POST /v1/Messaging/SmsPumpingProtection

operationId: `UpdateMessagingSmsPumpingProtection`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ProtectionMode` | string | yes | Protection mode for SMS pumping protection. Options: sms-pumping-protection, disabled. |
| `DefaultProtectionLevel` | string |  | Required when protection_mode is "sms-pumping-protection". Default SMS pumping protection level. Options: low, medium, high. Must be omitted when protection_mode is "disabled". |
| `MessageIntent` | string |  | Required when protection_mode is "sms-pumping-protection". Message intent/purpose for SMS pumping protection. Example: otp, marketing, etc. Options: otp, notifications, fraud, security, customercare, delivery, education, events, polling, announcement, marketing, ai_classification. Must be omitted when protection_mode is "disabled". |
| `CountrySpecificProtectionLevel` | object |  | Required when protection_mode is "sms-pumping-protection". JSON object mapping protection levels to country arrays. Must contain all four keys (low, medium, high, disabled) with their respective country arrays. Must be omitted when protection_mode is "disabled". |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.messaging_sms_pumping_protection` |
