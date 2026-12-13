# Twilio - Intelligence 1.0.0 — IntelligenceV2OperatorAttachment

## POST /v2/Services/{ServiceSid}/Operators/{OperatorSid}

operationId: `CreateOperatorAttachment`

Attach an Operator to a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `OperatorSid` | path | string | yes | The unique SID identifier of the Operator. Allows both Custom and Pre-built Operators. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `intelligence.v2.operator_attachment` |

## DELETE /v2/Services/{ServiceSid}/Operators/{OperatorSid}

operationId: `DeleteOperatorAttachment`

Detach an Operator from a Service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |
| `OperatorSid` | path | string | yes | The unique SID identifier of the Operator. Allows both Custom and Pre-built Operators. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
