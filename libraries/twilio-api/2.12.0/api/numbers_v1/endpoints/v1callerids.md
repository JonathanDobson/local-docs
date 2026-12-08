# Twilio - Numbers 1.0.0 — V1CallerIds

## POST /v1/CallerIds/SmsVerifications

operationId: `CreateSmsVerification`

Initiate SMS verification for a caller ID

Request body (application/json): `numbers.v1.sms_verification_request`

| Response | Description | Body |
|---|---|---|
| 201 | SMS verification initiated | `numbers.v1.sms_verification` |

## POST /v1/CallerIds/SmsVerificationChecks

operationId: `CreateSmsVerificationCheck`

Check SMS verification code

Request body (application/json): `numbers.v1.sms_verification_check_request`

| Response | Description | Body |
|---|---|---|
| 201 | Verification check result | `numbers.v1.sms_verification_check` |

## POST /v1/CallerIds/VoiceVerifications

operationId: `CreateVoiceVerification`

Initiate voice verification for a caller ID

Request body (application/json): `numbers.v1.voice_verification_request`

| Response | Description | Body |
|---|---|---|
| 201 | Voice verification initiated | `numbers.v1.voice_verification` |
