# Twilio - Accounts 1.0.0 — AccountsV1SecondaryAuthToken

## POST /v1/AuthTokens/Secondary

operationId: `CreateSecondaryAuthToken`

Create a new secondary Auth Token

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `SuppressEmailNotification` | boolean |  | Whether to suppress the email notification that Twilio sends to the owners and administrators of the account about this Auth Token change. Defaults to `false`, so Twilio sends the email. Set to `true` when rotating Auth Tokens across many subaccounts. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `accounts.v1.secondary_auth_token` |

## DELETE /v1/AuthTokens/Secondary

operationId: `DeleteSecondaryAuthToken`

Delete the secondary Auth Token from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SuppressEmailNotification` | query | boolean |  | Whether to suppress the email notification that Twilio sends to the owners and administrators of the account about this Auth Token change. Defaults to `false`, so Twilio sends the email. Set to `true` when rotating Auth Tokens across many subaccounts. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
