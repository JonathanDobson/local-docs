# Twilio - Trunking 1.0.0 — TrunkingV1Recording

## GET /v1/Trunks/{TrunkSid}/Recording

operationId: `FetchRecording`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to fetch the recording settings. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.recording` |

## POST /v1/Trunks/{TrunkSid}/Recording

operationId: `UpdateRecording`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk that will have its recording settings updated. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Mode` | `recording_enum_recording_mode` |  |  |
| `Trim` | `recording_enum_recording_trim` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.recording` |
