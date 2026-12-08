# Twilio - Video 1.0.0 — VideoV1RoomRecording

## GET /v1/Rooms/{RoomSid}/Recordings/{Sid}

operationId: `FetchRoomRecording`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource with the recording to fetch. |
| `Sid` | path | string | yes | The SID of the RoomRecording resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_recording` |

## DELETE /v1/Rooms/{RoomSid}/Recordings/{Sid}

operationId: `DeleteRoomRecording`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the RoomRecording resource to delete. |
| `Sid` | path | string | yes | The SID of the RoomRecording resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Rooms/{RoomSid}/Recordings

operationId: `ListRoomRecording`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the RoomRecording resources to read. |
| `Status` | query | `room_recording_enum_status` |  | Read only the recordings with this status. Can be: `processing`, `completed`, or `deleted`. |
| `SourceSid` | query | string |  | Read only the recordings that have this `source_sid`. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only recordings that started on or after this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) datetime with time zone. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only Recordings that started before this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) datetime with time zone. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
