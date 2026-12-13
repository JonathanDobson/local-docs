# Twilio - Verify 1.0.0 — VerifyV2NewChallenge

## POST /v2/Services/{ServiceSid}/Passkeys/Challenges

operationId: `CreateChallengePasskeys`

Create a Passkeys Challenge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `identity` | string |  |  |
| `factor_sid` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | object |
