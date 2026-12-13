# Twilio - Routes 1.0.0 — RoutesV2Trunk

## GET /v2/Trunks/{SipTrunkDomain}

operationId: `FetchTrunks`

Fetch the Inbound Processing Region assigned to a SIP Trunk.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SipTrunkDomain` | path | string | yes | The absolute URL of the SIP Trunk |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.trunks` |

## POST /v2/Trunks/{SipTrunkDomain}

operationId: `UpdateTrunks`

Assign an Inbound Processing Region to a SIP Trunk

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SipTrunkDomain` | path | string | yes | The absolute URL of the SIP Trunk |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `VoiceRegion` | string |  | The Inbound Processing Region used for this SIP Trunk for voice |
| `FriendlyName` | string |  | A human readable description of this resource, up to 64 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.trunks` |
