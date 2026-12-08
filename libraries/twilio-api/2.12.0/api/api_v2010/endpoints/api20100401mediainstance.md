# Twilio - Api 1.0.0 — Api20100401MediaInstance

## GET /2010-04-01/Accounts/{AccountSid}/Messages/{MessageSid}/Media/{Sid}.json

operationId: `FetchMedia`

Fetch a single Media resource associated with a specific Message resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) associated with the Media resource. |
| `MessageSid` | path | string | yes | The SID of the Message resource that is associated with the Media resource. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Media resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.message.media` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Messages/{MessageSid}/Media/{Sid}.json

operationId: `DeleteMedia`

Delete the Media resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that is associated with the Media resource. |
| `MessageSid` | path | string | yes | The SID of the Message resource that is associated with the Media resource. |
| `Sid` | path | string | yes | The unique identifier of the to-be-deleted Media resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
