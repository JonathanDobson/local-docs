# Twilio - Trusthub 1.0.0 — TrusthubV1A2PBrandRegistrationEmbeddedSessions

## POST /v1/A2PBrandRegistrations/{Id}/EmbeddedSessions

operationId: `CreateA2pBrandRegistrationEmbeddedSession`

Resume an A2P Brand Registration embedded session

Resume an A2P Brand Registration embedded compliance session. Returns the existing active session if one is still valid, or creates a new session if the previous one has expired.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Id` | path | string | yes | The unique identifier for the A2P Brand Registration, as returned in the `id` field when the brand registration was created. |

| Response | Description | Body |
|---|---|---|
| 200 | OK - An active session was returned, either an existing one that was reused or a newly issued one | `trusthub.v1.a2p_embedded_session` |
| 400 | Bad Request - Invalid registration id or registration is in a non-resumable state | object |
| 401 | Unauthorized - Invalid credentials | object |
| 403 | Forbidden - Account not enabled for A2P embeddable v2 | object |
| 404 | Not Found - A2P Brand Registration does not exist | object |
| 500 | Internal Server Error | object |
