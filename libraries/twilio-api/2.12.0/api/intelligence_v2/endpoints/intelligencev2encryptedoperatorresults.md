# Twilio - Intelligence 1.0.0 — IntelligenceV2EncryptedOperatorResults

## GET /v2/Transcripts/{TranscriptSid}/OperatorResults/Encrypted

operationId: `FetchEncryptedOperatorResults`

Fetch Public Key Encrypted Operator Results by TranscriptSid

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TranscriptSid` | path | string | yes | The unique SID identifier of the Transcript. |
| `Redacted` | query | boolean |  | Grant access to PII Redacted/Unredacted Operator Results. If redaction is enabled, the default is `true` to access redacted operator results. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.transcript.encrypted_operator_results` |
