# Twilio - Video 1.0.0 — VideoV1SubscribeRules

## GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribeRules

operationId: `FetchRoomParticipantSubscribeRule`

Returns a list of Subscribe Rules for the Participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the subscribe rules to fetch apply. |
| `ParticipantSid` | path | string | yes | The SID of the Participant resource with the subscribe rules to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant.room_participant_subscribe_rule` |

## POST /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribeRules

operationId: `UpdateRoomParticipantSubscribeRule`

Update the Subscribe Rules for the Participant

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource where the subscribe rules to update apply. |
| `ParticipantSid` | path | string | yes | The SID of the Participant resource to update the Subscribe Rules. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Rules` | object |  | A JSON-encoded array of subscribe rules. See the [Specifying Subscribe Rules](https://www.twilio.com/docs/video/api/track-subscriptions#specifying-sr) section for further information. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room.room_participant.room_participant_subscribe_rule` |
