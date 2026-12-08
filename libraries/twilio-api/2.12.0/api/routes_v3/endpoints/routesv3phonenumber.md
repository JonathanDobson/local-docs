# Twilio - Routes 1.0.0 — RoutesV3PhoneNumber

## GET /v3/PhoneNumbers/{phoneNumber}

operationId: `FetchPhoneNumber`

Fetch the Processing Region assigned to a phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `phoneNumber` | path | string | yes | The phone number in E.164 format |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v3.phone_number` |

## POST /v3/PhoneNumbers/{phoneNumber}

operationId: `UpdatePhoneNumber`

Assign an Processing Region to a phone number.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `phoneNumber` | path | string | yes | The phone number in E.164 format |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `voiceRegion` | string |  | The Inbound Processing Region used for this phone number for voice |
| `messagingRegion` | string |  | The Inbound Processing Region used for this phone number for messaging |
| `friendlyName` | string |  | A human readable description of this resource, up to 64 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v3.phone_number` |
