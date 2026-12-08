# Twilio - Intelligence 1.0.0 — IntelligenceV2OperatorResult

## GET /v2/Transcripts/{TranscriptSid}/OperatorResults

operationId: `ListOperatorResult`

Retrieve a list of Operator Results for the given Transcript.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TranscriptSid` | path | string | yes | A 34 character string that uniquely identifies this Transcript. |
| `Redacted` | query | boolean |  | Grant access to PII redacted/unredacted Language Understanding operator. If redaction is enabled, the default is True. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v2/Transcripts/{TranscriptSid}/OperatorResults/{OperatorSid}

operationId: `FetchOperatorResult`

Fetch a specific Operator Result for the given Transcript.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TranscriptSid` | path | string | yes | A 34 character string that uniquely identifies this Transcript. |
| `OperatorSid` | path | string | yes | A 34 character string that identifies this Language Understanding operator sid. |
| `Redacted` | query | boolean |  | Grant access to PII redacted/unredacted Language Understanding operator. If redaction is enabled, the default is True. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.transcript.operator_result` |
