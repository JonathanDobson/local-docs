# Twilio - Video 1.0.0 — VideoV1SubscribedTrack

## GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribedTracks/{Sid}

operationId: `FetchRoomParticipantSubscribedTrack`

Returns a single Track resource represented by `track_sid`.  Note: This is one resource with the Video API that requires a SID, be Track Name on the subscriber side is not guaranteed to be unique.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room where the Track resource to fetch is subscribed. |
| `ParticipantSid` | path | string | yes | The SID of the participant that subscribes to the Track resource to fetch. |
| `Sid` | path | string | yes | The SID of the RoomParticipantSubscribedTrack resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant.room_participant_subscribed_track` |

## GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribedTracks

operationId: `ListRoomParticipantSubscribedTrack`

Returns a list of tracks that are subscribed for the participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource with the Track resources to read. |
| `ParticipantSid` | path | string | yes | The SID of the participant that subscribes to the Track resources to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
