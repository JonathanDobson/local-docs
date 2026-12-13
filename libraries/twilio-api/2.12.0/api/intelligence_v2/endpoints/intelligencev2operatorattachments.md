# Twilio - Intelligence 1.0.0 — IntelligenceV2OperatorAttachments

## GET /v2/Services/{ServiceSid}/Operators

operationId: `FetchOperatorAttachments`

Retrieve Operators attached to a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.operator_attachments` |
