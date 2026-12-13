# Twilio - Routes 1.0.0 — RoutesV3ShortCode

## GET /v3/ShortCodes/{isoCountryCode}/{shortCode}

operationId: `FetchShortCode`

Fetch the Processing Region assigned to a short code.

Fetch the Processing Region assigned to a short code. Short codes only support a Messaging region; Voice is not supported.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `isoCountryCode` | path | string | yes | The ISO country code of the short code |
| `shortCode` | path | string | yes | The short code |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v3.short_code` |

## POST /v3/ShortCodes/{isoCountryCode}/{shortCode}

operationId: `UpdateShortCode`

Assign an Processing Region to a short code.

Assign an Processing Region to a short code. Short codes only support a Messaging region; Voice is not supported.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `isoCountryCode` | path | string | yes | The ISO country code of the short code |
| `shortCode` | path | string | yes | The short code |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `messagingRegion` | string |  | The Processing Region used for this short code for messaging |
| `friendlyName` | string |  | A human readable description of this resource, up to 64 characters. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `routes.v3.short_code` |
