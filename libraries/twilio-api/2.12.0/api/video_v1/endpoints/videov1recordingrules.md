# Twilio - Video 1.0.0 — VideoV1RecordingRules

## GET /v1/Rooms/{RoomSid}/RecordingRules

operationId: `FetchRoomRecordingRule`

Returns a list of Recording Rules for the Room.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the recording rules to fetch apply. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_recording_rule` |

## POST /v1/Rooms/{RoomSid}/RecordingRules

operationId: `UpdateRoomRecordingRule`

Update the Recording Rules for the Room

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the recording rules to update apply. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Rules` | object |  | A JSON-encoded array of recording rules. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_recording_rule` |
