# Twilio - Video 1.0.0 — VideoV1Anonymize

## POST /v1/Rooms/{RoomSid}/Participants/{Sid}/Anonymize

operationId: `UpdateRoomParticipantAnonymize`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the room with the participant to update. |
| `Sid` | path | string | yes | The SID of the RoomParticipant resource to update. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant.room_participant_anonymize` |
