# Twilio - Api 1.0.0 — Api20100401OutgoingCallerId

## GET /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds/{Sid}.json

operationId: `FetchOutgoingCallerId`

Fetch an outgoing-caller-id belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OutgoingCallerId resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the OutgoingCallerId resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.outgoing_caller_id` |

## POST /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds/{Sid}.json

operationId: `UpdateOutgoingCallerId`

Updates the caller-id

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OutgoingCallerId resources to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the OutgoingCallerId resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.outgoing_caller_id` |

## DELETE /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds/{Sid}.json

operationId: `DeleteOutgoingCallerId`

Delete the caller-id specified from the account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OutgoingCallerId resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the OutgoingCallerId resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds.json

operationId: `ListOutgoingCallerId`

Retrieve a list of outgoing-caller-ids belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the OutgoingCallerId resources to read. |
| `PhoneNumber` | query | string (phone-number) |  | The phone number of the OutgoingCallerId resources to read. |
| `FriendlyName` | query | string |  | The string that identifies the OutgoingCallerId resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
