# Twilio - Intelligence 1.0.0 — IntelligenceV2EncryptedSentences

## GET /v2/Transcripts/{TranscriptSid}/Sentences/Encrypted

operationId: `FetchEncryptedSentences`

Fetch Public Key Encrypted Sentences by TranscriptSid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TranscriptSid` | path | string | yes | The unique SID identifier of the Transcript. |
| `Redacted` | query | boolean |  | Grant access to PII Redacted/Unredacted Sentences. If redaction is enabled, the default is `true` to access redacted sentences. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.transcript.encrypted_sentences` |
