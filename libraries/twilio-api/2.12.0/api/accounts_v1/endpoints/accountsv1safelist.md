# Twilio - Accounts 1.0.0 — AccountsV1Safelist

## GET /v1/SafeList/Numbers

operationId: `FetchSafelist`

Check if a phone number or phone number 1k prefix exists in SafeList.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | query | string |  | The phone number or phone number 1k prefix to be fetched from SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.safelist` |

## POST /v1/SafeList/Numbers

operationId: `CreateSafelist`

Add a new phone number or phone number 1k prefix to SafeList.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumber` | string | yes | The phone number or phone number 1k prefix to be added in SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `accounts.v1.safelist` |

## DELETE /v1/SafeList/Numbers

operationId: `DeleteSafelist`

Remove a phone number or phone number 1k prefix from SafeList.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | query | string |  | The phone number or phone number 1k prefix to be removed from SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
