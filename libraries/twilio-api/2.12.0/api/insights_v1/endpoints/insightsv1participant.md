# Twilio - Insights 1.0.0 — InsightsV1Participant

## GET /v1/Video/Rooms/{RoomSid}/Participants/{ParticipantSid}

operationId: `FetchVideoParticipantSummary`

Get Video Log Analyzer data for a Room Participant.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource. |
| `ParticipantSid` | path | string | yes | The SID of the Participant resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.video_room_summary.video_participant_summary` |

## GET /v1/Video/Rooms/{RoomSid}/Participants

operationId: `ListVideoParticipantSummary`

Get a list of room participants.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `RoomSid` | path | string | yes | The SID of the Room resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
