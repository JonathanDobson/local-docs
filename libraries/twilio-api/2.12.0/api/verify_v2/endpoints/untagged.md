# Twilio - Verify 1.0.0 — untagged

## POST /v2/Services/{ServiceSid}/Passkeys/VerifyFactor

operationId: `UpdatePasskeysFactor`

Verify a Passkeys Factor

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | A [base64url](https://base64.guru/standards/base64url) encoded representation of `rawId`. |
| `rawId` | string |  | The globally unique identifier for this `PublicKeyCredential`. |
| `authenticatorAttachment` | string enum: platform, cross-platform |  | A string that indicates the mechanism by which the WebAuthn implementation is attached to the authenticator at the time the associated `navigator.credentials.create()` or `navigator.credentials.get()` call completes. |
| `type` | string enum: public-key |  | The valid credential types supported by the API. The values of this enumeration are used for versioning the `AuthenticatorAssertion` and `AuthenticatorAttestation` structures according to the type of the authenticator. |
| `response` | object | yes | The result of a WebAuthn credential registration via `navigator.credentials.create()`, as specified in [AuthenticatorAttestationResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse). |

| Response | Description | Body |
|---|---|---|
| 200 | Created | object |

## POST /v2/Services/{ServiceSid}/Passkeys/ApproveChallenge

operationId: `UpdateChallengePasskeys`

Approve a Passkeys Challenge

Approve a Passkeys challenge

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The unique SID identifier of the Service. |

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | A [base64url](https://base64.guru/standards/base64url) encoded representation of `rawId`. |
| `rawId` | string | yes | The globally unique identifier for this `PublicKeyCredential`. |
| `authenticatorAttachment` | string enum: platform, cross-platform | yes | A string that indicates the mechanism by which the WebAuthn implementation is attached to the authenticator at the time the associated `navigator.credentials.create()` or `navigator.credentials.get()` call completes. |
| `type` | string enum: public-key |  | The valid credential types supported by the API. The values of this enumeration are used for versioning the `AuthenticatorAssertion` and `AuthenticatorAttestation` structures according to the type of the authenticator. |
| `response` | object | yes | The result of a WebAuthn authentication via a `navigator.credentials.get()` request, as specified in [AuthenticatorAttestationResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse). |

| Response | Description | Body |
|---|---|---|
| 200 | Approved | object |
