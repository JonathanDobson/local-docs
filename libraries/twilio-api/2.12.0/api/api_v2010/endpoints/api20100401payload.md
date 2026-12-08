# Twilio - Api 1.0.0 — Api20100401Payload

## GET /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults/{AddOnResultSid}/Payloads/{Sid}.json

operationId: `FetchRecordingAddOnResultPayload`

Fetch an instance of a result payload

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult Payload resource to fetch. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the AddOnResult resource that contains the payload to fetch belongs. |
| `AddOnResultSid` | path | string | yes | The SID of the AddOnResult to which the payload to fetch belongs. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording AddOnResult Payload resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.recording.recording_add_on_result.recording_add_on_result_payload` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults/{AddOnResultSid}/Payloads/{Sid}.json

operationId: `DeleteRecordingAddOnResultPayload`

Delete a payload from the result along with all associated Data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult Payload resources to delete. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the AddOnResult resource that contains the payloads to delete belongs. |
| `AddOnResultSid` | path | string | yes | The SID of the AddOnResult to which the payloads to delete belongs. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Recording AddOnResult Payload resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/Recordings/{ReferenceSid}/AddOnResults/{AddOnResultSid}/Payloads.json

operationId: `ListRecordingAddOnResultPayload`

Retrieve a list of payloads belonging to the AddOnResult

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording AddOnResult Payload resources to read. |
| `ReferenceSid` | path | string | yes | The SID of the recording to which the AddOnResult resource that contains the payloads to read belongs. |
| `AddOnResultSid` | path | string | yes | The SID of the AddOnResult to which the payloads to read belongs. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
