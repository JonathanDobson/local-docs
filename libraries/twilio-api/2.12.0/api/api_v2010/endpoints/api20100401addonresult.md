# Twilio - Api 1.0.0 — Api20100401AddOnResult

## GET /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults/{Sid}.json

operationId: `FetchRecordingAddOnResult`

Fetch an instance of an AddOnResult

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult resource to fetch. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the result to fetch belongs. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording AddOnResult resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.recording.recording_add_on_result` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults/{Sid}.json

operationId: `DeleteRecordingAddOnResult`

Delete a result and purge all associated Payloads

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult resources to delete. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the result to delete belongs. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording AddOnResult resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults.json

operationId: `ListRecordingAddOnResult`

Retrieve a list of results belonging to the recording

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult resources to read. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the result to read belongs. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
