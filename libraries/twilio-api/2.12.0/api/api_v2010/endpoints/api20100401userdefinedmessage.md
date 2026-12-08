# Twilio - Api 1.0.0 — Api20100401UserDefinedMessage

## POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/UserDefinedMessages.json

operationId: `CreateUserDefinedMessage`

Create a new User Defined Message for the given Call SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created User Defined Message. |
| `CallSid` | path | string | yes | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the User Defined Message is associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Content` | string | yes | The User Defined Message in the form of URL-encoded JSON string. |
| `IdempotencyKey` | string |  | A unique string value to identify API call. This should be a unique string value per API call and can be a randomly generated. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.call.user_defined_message` |
