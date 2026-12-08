# Twilio - Verify 1.0.0 — VerifyV2Safelist

## POST /v2/SafeList/Numbers

operationId: `CreateSafelist`

Add a new phone number to SafeList.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumber` | string | yes | The phone number to be added in SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.safelist` |

## GET /v2/SafeList/Numbers/{PhoneNumber}

operationId: `FetchSafelist`

Check if a phone number exists in SafeList.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string | yes | The phone number to be fetched from SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.safelist` |

## DELETE /v2/SafeList/Numbers/{PhoneNumber}

operationId: `DeleteSafelist`

Remove a phone number from SafeList.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string | yes | The phone number to be removed from SafeList. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
