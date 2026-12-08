# Twilio - Trusthub 1.0.0 — TrusthubV1A2PBrandRegistrations

## POST /v1/A2PBrandRegistrations

operationId: `CreateA2pBrandRegistration`

Create an A2P Brand Registration

Create a new A2P Brand Registration and initialize an embedded compliance session.

Request body (application/json): `trusthub.v1.a2p_brand_registration_request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.a2p_embedded_session` |
| 400 | Bad Request - Validation failure or invalid request | object |
| 401 | Unauthorized - Invalid credentials | object |
| 403 | Forbidden - Account not enabled for A2P embeddable v2 | object |
| 500 | Internal Server Error | object |
