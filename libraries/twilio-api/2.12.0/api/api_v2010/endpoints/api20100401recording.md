# Twilio - Api 1.0.0 — Api20100401Recording

## GET /2010-04-01/Accounts/{AccountSid}/Recordings/{Sid}.json

operationId: `FetchRecording`

Fetch an instance of a recording

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording resource to fetch. |
| `IncludeSoftDeleted` | query | boolean |  | A boolean parameter indicating whether to retrieve soft deleted recordings or not. Recordings metadata are kept after deletion for a retention period of 40 days. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.recording` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Recordings/{Sid}.json

operationId: `DeleteRecording`

Delete a recording from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/Recordings.json

operationId: `ListRecording`

Retrieve a list of recordings belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resources to read. |
| `DateCreated` | query | string (date-time) |  | Only include recordings that were created on this date. Specify a date as `YYYY-MM-DD` in GMT, for example: `2009-07-06`, to read recordings that were created on this date. You can also specify an inequality, such as `DateCreated<=YYYY-MM-DD`, to read recordings that were created on or before midnight of this date, and `DateCreated>=YYYY-MM-DD` to read recordings that were created on or after midnight of this date. |
| `DateCreated<` | query | string (date-time) |  | Only include recordings that were created on this date. Specify a date as `YYYY-MM-DD` in GMT, for example: `2009-07-06`, to read recordings that were created on this date. You can also specify an inequality, such as `DateCreated<=YYYY-MM-DD`, to read recordings that were created on or before midnight of this date, and `DateCreated>=YYYY-MM-DD` to read recordings that were created on or after midnight of this date. |
| `DateCreated>` | query | string (date-time) |  | Only include recordings that were created on this date. Specify a date as `YYYY-MM-DD` in GMT, for example: `2009-07-06`, to read recordings that were created on this date. You can also specify an inequality, such as `DateCreated<=YYYY-MM-DD`, to read recordings that were created on or before midnight of this date, and `DateCreated>=YYYY-MM-DD` to read recordings that were created on or after midnight of this date. |
| `CallSid` | query | string |  | The [Call](https://www.twilio.com/docs/voice/api/call-resource) SID of the resources to read. |
| `ConferenceSid` | query | string |  | The Conference SID that identifies the conference associated with the recording to read. |
| `IncludeSoftDeleted` | query | boolean |  | A boolean parameter indicating whether to retrieve soft deleted recordings or not. Recordings metadata are kept after deletion for a retention period of 40 days. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
