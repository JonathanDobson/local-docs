# Twilio - Routes 1.0.0 — RoutesV2SipDomain

## GET /v2/SipDomains/{SipDomain}

operationId: `FetchSipDomain`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SipDomain` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.sip_domain` |

## POST /v2/SipDomains/{SipDomain}

operationId: `UpdateSipDomain`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SipDomain` | path | string | yes |  |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `VoiceRegion` | string |  |  |
| `FriendlyName` | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.sip_domain` |
