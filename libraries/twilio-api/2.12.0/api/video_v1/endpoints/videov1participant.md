# Twilio - Video 1.0.0 — VideoV1Participant

## GET /v1/Rooms/{RoomSid}/Participants/{Sid}

operationId: `FetchRoomParticipant`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the Participant resource to fetch. |
| `Sid` | path | string | yes | The SID of the RoomParticipant resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant` |

## POST /v1/Rooms/{RoomSid}/Participants/{Sid}

operationId: `UpdateRoomParticipant`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the participant to update. |
| `Sid` | path | string | yes | The SID of the RoomParticipant resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `room_participant_enum_status` |  |  |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `video.v1.room.room_participant` |

## GET /v1/Rooms/{RoomSid}/Participants

operationId: `ListRoomParticipant`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the Participant resources to read. |
| `Status` | query | `room_participant_enum_status` |  | Read only the participants with this status. Can be: `connected` or `disconnected`. For `in-progress` Rooms the default Status is `connected`, for `completed` Rooms only `disconnected` Participants are returned. |
| `Identity` | query | string |  | Read only the Participants with this [User](https://www.twilio.com/docs/chat/rest/user-resource) `identity` value. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only Participants that started after this date in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only Participants that started before this date in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
