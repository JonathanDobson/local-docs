# Twilio - Numbers 1.0.0 — NumbersV1SenderIdRegistrationEmbeddedSession

## POST /v1/SenderIdRegistrations/{BundleSid}/EmbeddedSessions

operationId: `CreateSenderIdRegistrationEmbeddedSession`

Create Embedded Session

Creates a new embedded Persona inquiry session for an existing registration in DRAFT or TWILIO_REJECTED status. Use this to resume an incomplete registration or resubmit a rejected one.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `BundleSid` | path | string | yes | The unique identifier of the registration (BU-prefixed). |

Request body (application/json): `numbers.v1.create_embedded_session_request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v1.create_embedded_session_response` |
| 400 | Bad Request | object |
| 404 | Not Found | object |
| 409 | Conflict - Registration not in editable state | object |
| 500 | Internal Server Error | object |
