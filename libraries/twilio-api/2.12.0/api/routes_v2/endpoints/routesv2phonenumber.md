# Twilio - Routes 1.0.0 — RoutesV2PhoneNumber

## GET /v2/PhoneNumbers/{PhoneNumber}

operationId: `FetchPhoneNumber`

Fetch the Inbound Processing Region assigned to a phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string | yes | The phone number in E.164 format |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.phone_number` |

## POST /v2/PhoneNumbers/{PhoneNumber}

operationId: `UpdatePhoneNumber`

Assign an Inbound Processing Region to a phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string | yes | The phone number in E.164 format |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `VoiceRegion` | string |  | The Inbound Processing Region used for this phone number for voice |
| `FriendlyName` | string |  | A human readable description of this resource, up to 64 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v2.phone_number` |
