# Twilio - Trusthub 1.0.0 — TrusthubV1A2PCampaignRegistrations

## POST /v1/A2PCampaignRegistrations

operationId: `CreateA2pCampaignRegistration`

Create an A2P Campaign Registration

Create a new A2P Campaign Registration and initialize an embedded compliance session.

Request body (application/json): `trusthub.v1.a2p_campaign_registration_request`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.a2p_embedded_session` |
| 400 | Bad Request - Validation failure or invalid request | object |
| 401 | Unauthorized - Invalid credentials | object |
| 403 | Forbidden - Account not enabled for A2P embeddable v2 | object |
| 500 | Internal Server Error | object |
