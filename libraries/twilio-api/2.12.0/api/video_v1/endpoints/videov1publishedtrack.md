# Twilio - Video 1.0.0 — VideoV1PublishedTrack

## GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/PublishedTracks/{Sid}

operationId: `FetchRoomParticipantPublishedTrack`

Returns a single Track resource represented by TrackName or SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the Track resource to fetch is published. |
| `ParticipantSid` | path | string | yes | The SID of the Participant resource with the published track to fetch. |
| `Sid` | path | string | yes | The SID of the RoomParticipantPublishedTrack resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant.room_participant_published_track` |

## GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/PublishedTracks

operationId: `ListRoomParticipantPublishedTrack`

Returns a list of tracks associated with a given Participant. Only `currently` Published Tracks are in the list resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the Track resources to read are published. |
| `ParticipantSid` | path | string | yes | The SID of the Participant resource with the published tracks to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
