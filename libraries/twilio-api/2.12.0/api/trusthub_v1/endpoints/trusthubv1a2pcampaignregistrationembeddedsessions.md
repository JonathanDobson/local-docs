# Twilio - Trusthub 1.0.0 — TrusthubV1A2PCampaignRegistrationEmbeddedSessions

## POST /v1/A2PCampaignRegistrations/{Id}/EmbeddedSessions

operationId: `CreateA2pCampaignRegistrationEmbeddedSession`

Resume an A2P Campaign Registration embedded session

Resume an A2P Campaign Registration embedded compliance session. Returns the existing active session if one is still valid, or creates a new session if the previous one has expired.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Id` | path | string | yes | The unique identifier for the A2P Campaign Registration. This is the A2P Campaign Registration ID (formatted `tri1.us1.account.AC.../registration.BU...`) returned in the `id` field when the campaign registration was created. For a campaign in FAILED status, use the Messaging Service SID (`MG...`) of the campaign instead. |

| Response | Description | Body |
|---|---|---|
| 200 | OK - An active session was returned, either an existing one that was reused or a newly issued one | `trusthub.v1.a2p_embedded_session` |
| 400 | Bad Request - Invalid registration id or Messaging Service SID, or registration is in a non-resumable state | object |
| 401 | Unauthorized - Invalid credentials | object |
| 403 | Forbidden - Account not enabled for A2P embeddable v2 | object |
| 404 | Not Found - A2P Campaign Registration does not exist | object |
| 500 | Internal Server Error | object |
