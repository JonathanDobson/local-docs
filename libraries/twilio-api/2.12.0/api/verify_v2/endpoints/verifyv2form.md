# Twilio - Verify 1.0.0 — VerifyV2Form

## GET /v2/Forms/{FormType}

operationId: `FetchForm`

Fetch the forms for a specific Form Type.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `FormType` | path | `form_enum_form_types` | yes | The Type of this Form. Currently only `form-push` is supported. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.form` |
