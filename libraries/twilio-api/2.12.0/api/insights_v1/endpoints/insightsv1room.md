# Twilio - Insights 1.0.0 — InsightsV1Room

## GET /v1/Video/Rooms/{RoomSid}

operationId: `FetchVideoRoomSummary`

Get Video Log Analyzer data for a Room.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.video_room_summary` |

## GET /v1/Video/Rooms

operationId: `ListVideoRoomSummary`

Get a list of Programmable Video Rooms.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomType` | query | array of `video_room_summary_enum_room_type` |  | Type of room. Can be `go`, `peer_to_peer`, `group`, or `group_small`. |
| `Codec` | query | array of `video_room_summary_enum_codec` |  | Codecs used by participants in the room. Can be `VP8`, `H264`, or `VP9`. |
| `RoomName` | query | string |  | Room friendly name. |
| `CreatedAfter` | query | string (date-time) |  | Only read rooms that started on or after this ISO 8601 timestamp. |
| `CreatedBefore` | query | string (date-time) |  | Only read rooms that started before this ISO 8601 timestamp. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
