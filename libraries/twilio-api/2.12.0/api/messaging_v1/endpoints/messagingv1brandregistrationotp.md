# Twilio - Messaging 1.0.0 — MessagingV1BrandRegistrationOtp

## POST /v1/a2p/BrandRegistrations/{BrandRegistrationSid}/SmsOtp

operationId: `CreateBrandRegistrationOtp`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BrandRegistrationSid` | path | string | yes | Brand Registration Sid of Sole Proprietor Brand. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.brand_registrations.brand_registration_otp` |
