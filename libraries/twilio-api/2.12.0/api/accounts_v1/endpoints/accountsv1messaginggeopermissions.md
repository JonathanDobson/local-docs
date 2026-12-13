# Twilio - Accounts 1.0.0 — AccountsV1MessagingGeopermissions

## GET /v1/Messaging/GeoPermissions

operationId: `FetchMessagingGeopermissions`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CountryCode` | query | string |  | The country code to filter the geo permissions. If provided, only the geo permission for the specified country will be returned. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.messaging_geopermissions` |

## PATCH /v1/Messaging/GeoPermissions

operationId: `UpdateMessagingGeopermissions`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Permissions` | array of | yes | A list of objects where each object represents the Geo Permission to be updated. Each object contains the following fields: `country_code`, unique code for each country of Geo Permission; `type`, permission type of the Geo Permission i.e. country; `enabled`, configure true for enabling the Geo Permission, false for disabling the Geo Permission. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `accounts.v1.messaging_geopermissions` |
