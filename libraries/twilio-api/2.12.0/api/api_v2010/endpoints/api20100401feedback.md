# Twilio - Api 1.0.0 — Api20100401Feedback

## POST /2010-04-01/Accounts/{AccountSid}/Messages/{MessageSid}/Feedback.json

operationId: `CreateMessageFeedback`

Create Message Feedback to confirm a tracked user action was performed by the recipient of the associated Message

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) associated with the Message resource for which to create MessageFeedback. |
| `MessageSid` | path | string | yes | The SID of the Message resource for which to create MessageFeedback. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Outcome` | `message_feedback_enum_outcome` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.message.message_feedback` |
