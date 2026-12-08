# Twilio - Api 1.0.0 — Api20100401NewSigningKey

## POST /2010-04-01/Accounts/{AccountSid}/SigningKeys.json

operationId: `CreateNewSigningKey`

Create a new Signing Key for the account making the request.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will be responsible for the new Key resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.new_signing_key` |
