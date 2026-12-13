# Twilio - Verify 1.0.0 — VerifyV2VerificationCheck

## POST /v2/Services/{ServiceSid}/VerificationCheck

operationId: `CreateVerificationCheck`

challenge a specific Verification Check.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the verification [Service](https://www.twilio.com/docs/verify/api/service) to create the resource under. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Code` | string |  | The 4-10 character string being verified. |
| `To` | string |  | The phone number or [email](https://www.twilio.com/docs/verify/email) to verify. Either this parameter or the `verification_sid` must be specified. Phone numbers must be in [E.164 format](https://www.twilio.com/docs/glossary/what-e164). |
| `VerificationSid` | string |  | A SID that uniquely identifies the Verification Check. Either this parameter or the `to` phone number/[email](https://www.twilio.com/docs/verify/email) must be specified. |
| `Amount` | string |  | The amount of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `Payee` | string |  | The payee of the associated PSD2 compliant transaction. Requires the PSD2 Service flag enabled. |
| `SnaClientToken` | string |  | A sna client token received in sna url invocation response needs to be passed in Verification Check request and should match to get successful response. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.verification_check` |
| 200 | OK | `verify.v2.service.verification_check` |
