# Twilio - Video 1.0.0 — VideoV1Transcriptions

## GET /v1/Rooms/{RoomSid}/Transcriptions/{Ttid}

operationId: `FetchRoomTranscriptions`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the transcriptions resource to fetch. |
| `Ttid` | path | string | yes | The Twilio type id of the transcriptions resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_transcriptions` |

## POST /v1/Rooms/{RoomSid}/Transcriptions/{Ttid}

operationId: `UpdateRoomTranscriptions`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the transcriptions resource to update. |
| `Ttid` | path | string | yes | The Twilio type id of the transcriptions resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `room_transcriptions_enum_status` |  |  |
| `Configuration` | object |  | A collection of properties that describe transcription behaviour. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `video.v1.room.room_transcriptions` |

## GET /v1/Rooms/{RoomSid}/Transcriptions

operationId: `ListRoomTranscriptions`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the transcriptions resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Rooms/{RoomSid}/Transcriptions

operationId: `CreateRoomTranscriptions`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room new transcriptions resource to be created. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Configuration` | object |  | A collection of properties that describe transcription behaviour. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `video.v1.room.room_transcriptions` |
