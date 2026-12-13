# Twilio - Intelligence 1.0.0 — IntelligenceV2Sentence

## GET /v2/Transcripts/{TranscriptSid}/Sentences

operationId: `ListSentence`

Get all Transcript Sentences by TranscriptSid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TranscriptSid` | path | string | yes | The unique SID identifier of the Transcript. |
| `Redacted` | query | boolean |  | Grant access to PII Redacted/Unredacted Sentences. If redaction is enabled, the default is `true` to access redacted sentences. |
| `WordTimestamps` | query | boolean |  | Returns word level timestamps information, if word_timestamps is enabled. The default is `false`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 5000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
