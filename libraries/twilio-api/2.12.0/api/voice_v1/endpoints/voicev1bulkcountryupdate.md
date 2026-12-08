# Twilio - Voice 1.0.0 — VoiceV1BulkCountryUpdate

## POST /v1/DialingPermissions/BulkCountryUpdates

operationId: `CreateDialingPermissionsCountryBulkUpdate`

Create a bulk update request to change voice dialing country permissions of one or more countries identified by the corresponding [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UpdateRequest` | string | yes | URL encoded JSON array of update objects. example : `[ { "iso_code": "GB", "low_risk_numbers_enabled": "true", "high_risk_special_numbers_enabled":"true", "high_risk_tollfraud_numbers_enabled": "false" } ]` |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.dialing_permissions.dialing_permissions_country_bulk_update` |
