# Twilio - Api 1.0.0 — Api20100401Transcription

## GET /2010-04-01/Accounts/{AccountSid}/Transcriptions/{Sid}.json

operationId: `FetchTranscription`

Fetch an instance of a Transcription

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Transcription resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Transcription resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.transcription` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Transcriptions/{Sid}.json

operationId: `DeleteTranscription`

Delete a transcription from the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Transcription resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Transcription resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/Transcriptions.json

operationId: `ListTranscription`

Retrieve a list of transcriptions belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Transcription resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
