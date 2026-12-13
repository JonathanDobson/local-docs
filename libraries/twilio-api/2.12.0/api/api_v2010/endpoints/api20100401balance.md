# Twilio - Api 1.0.0 — Api20100401Balance

## GET /2010-04-01/Accounts/{AccountSid}/Balance.json

operationId: `FetchBalance`

Fetch the balance for an Account based on Account Sid. Balance changes may not be reflected immediately. Child accounts do not contain balance information

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The unique SID identifier of the Account. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.balance` |
