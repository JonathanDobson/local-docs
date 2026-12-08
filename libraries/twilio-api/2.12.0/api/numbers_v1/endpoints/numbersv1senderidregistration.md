# Twilio - Numbers 1.0.0 — NumbersV1SenderIdRegistration

## POST /v1/SenderIdRegistrations

operationId: `CreateSenderIdRegistration`

Create Sender ID Registration

Creates a new sender ID registration and initializes an embedded Persona inquiry session. Returns registration details and embedded session credentials for rendering the Compliance Embeddable UI.

Request body (application/json): `numbers.v1.create_embedded_registration_request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `numbers.v1.create_embedded_registration_response` |
| 400 | Bad Request | object |
| 500 | Internal Server Error | object |
