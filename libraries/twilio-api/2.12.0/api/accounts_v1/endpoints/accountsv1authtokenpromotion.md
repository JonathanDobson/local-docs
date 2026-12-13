# Twilio - Accounts 1.0.0 — AccountsV1AuthTokenPromotion

## POST /v1/AuthTokens/Promote

operationId: `UpdateAuthTokenPromotion`

Promote the secondary Auth Token to primary. After promoting the new token, all requests to Twilio using your old primary Auth Token will result in an error.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `SuppressEmailNotification` | boolean |  | Whether to suppress the email notification that Twilio sends to the owners and administrators of the account about this Auth Token change. Defaults to `false`, so Twilio sends the email. Set to `true` when rotating Auth Tokens across many subaccounts. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.auth_token_promotion` |
