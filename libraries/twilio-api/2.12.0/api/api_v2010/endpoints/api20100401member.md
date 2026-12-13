# Twilio - Api 1.0.0 — Api20100401Member

## GET /2010-04-01/Accounts/{AccountSid}/Queues/{QueueSid}/Members/{CallSid}.json

operationId: `FetchMember`

Fetch a specific member from the queue

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Member resource(s) to fetch. |
| `QueueSid` | path | string | yes | The SID of the Queue in which to find the members to fetch. |
| `CallSid` | path | string | yes | The [Call](https://www.twilio.com/docs/voice/api/call-resource) SID of the resource(s) to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.queue.member` |

## POST /2010-04-01/Accounts/{AccountSid}/Queues/{QueueSid}/Members/{CallSid}.json

operationId: `UpdateMember`

Dequeue a member from a queue and have the member's call begin executing the TwiML document at that URL

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Member resource(s) to update. |
| `QueueSid` | path | string | yes | The SID of the Queue in which to find the members to update. |
| `CallSid` | path | string | yes | The [Call](https://www.twilio.com/docs/voice/api/call-resource) SID of the resource(s) to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Url` | string (uri) | yes | The absolute URL of the Queue resource. |
| `Method` | string (http-method) enum: GET, POST |  | How to pass the update request data. Can be `GET` or `POST` and the default is `POST`. `POST` sends the data as encoded form data and `GET` sends the data as query parameters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.queue.member` |

## GET /2010-04-01/Accounts/{AccountSid}/Queues/{QueueSid}/Members.json

operationId: `ListMember`

Retrieve the members of the queue

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Member resource(s) to read. |
| `QueueSid` | path | string | yes | The SID of the Queue in which to find the members |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
