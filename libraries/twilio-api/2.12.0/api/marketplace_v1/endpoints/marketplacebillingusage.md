# Twilio - Marketplace 1.0.0 — MarketplaceBillingUsage

## POST /v1/InstalledAddOns/{InstalledAddOnSid}/Usage

operationId: `CreateBillingUsage`

Allows Twilio Marketplace publishers to manually report customer usage on No-code Partner Listings that they own.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `InstalledAddOnSid` | path | string | yes | Customer Installation SID to report usage on. |

Request body (application/json): `marketplace.v1.installed_add_on.installed_add_on_usage`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `marketplace.v1.installed_add_on.installed_add_on_usage` |
