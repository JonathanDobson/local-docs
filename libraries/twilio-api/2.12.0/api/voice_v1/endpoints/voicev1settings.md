# Twilio - Voice 1.0.0 — VoiceV1Settings

## GET /v1/Settings

operationId: `FetchDialingPermissionsSettings`

Retrieve voice dialing permissions inheritance for the sub-account

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.dialing_permissions.dialing_permissions_settings` |

## POST /v1/Settings

operationId: `UpdateDialingPermissionsSettings`

Update voice dialing permissions inheritance for the sub-account

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `DialingPermissionsInheritance` | boolean |  | `true` for the sub-account to inherit voice dialing permissions from the Master Project; otherwise `false`. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `voice.v1.dialing_permissions.dialing_permissions_settings` |
