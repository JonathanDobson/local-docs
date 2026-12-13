# Twilio - Intelligence 1.0.0 — IntelligenceV2Media

## GET /v2/Transcripts/{Sid}/Media

operationId: `FetchMedia`

Get download URLs for media if possible

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique SID identifier of the Transcript. |
| `Redacted` | query | boolean |  | Grant access to PII Redacted/Unredacted Media. If redaction is enabled, the default is `true` to access redacted media. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.transcript.media` |
