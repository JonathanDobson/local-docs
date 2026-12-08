# Twilio - Video 1.0.0 — VideoV1Room

## GET /v1/Rooms/{Sid}

operationId: `FetchRoom`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Room resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.room` |

## POST /v1/Rooms/{Sid}

operationId: `UpdateRoom`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Room resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `room_enum_room_status` | yes |  |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `video.v1.room` |

## GET /v1/Rooms

operationId: `ListRoom`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `room_enum_room_status` |  | Read only the rooms with this status. Can be: `in-progress` (default) or `completed` |
| `UniqueName` | query | string |  | Read only rooms with the this `unique_name`. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only rooms that started on or after this date, given as `YYYY-MM-DD`. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only rooms that started before this date, given as `YYYY-MM-DD`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Rooms

operationId: `CreateRoom`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `EnableTurn` | boolean |  | Deprecated, now always considered to be true. |
| `Type` | `room_enum_room_type` |  |  |
| `UniqueName` | string |  | An application-defined string that uniquely identifies the resource. It can be used as a `room_sid` in place of the resource's `sid` in the URL to address the resource, assuming it does not contain any [reserved characters](https://tools.ietf.org/html/rfc3986#section-2.2) that would need to be URL encoded. This value is unique for `in-progress` rooms. SDK clients can use this name to connect to the room. REST API clients can use this name in place of the Room SID to interact with the room as long as the room is `in-progress`. |
| `StatusCallback` | string (uri) |  | The URL Twilio should call using the `status_callback_method` to send status information to your application on every room event. See [Status Callbacks](https://www.twilio.com/docs/video/api/status-callbacks) for more info. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method Twilio should use to call `status_callback`. Can be `POST` or `GET`. |
| `MaxParticipants` | integer |  | The maximum number of concurrent Participants allowed in the room. The maximum allowed value is 50. |
| `RecordParticipantsOnConnect` | boolean |  | Whether to start recording when Participants connect. |
| `TranscribeParticipantsOnConnect` | boolean |  | Whether to start transcriptions when Participants connect. If TranscriptionsConfiguration is not provided, default settings will be used. |
| `VideoCodecs` | array of `room_enum_video_codec` |  | An array of the video codecs that are supported when publishing a track in the room. Can be: `VP8` and `H264`. |
| `MediaRegion` | string |  | The region for the Room's media server. Can be one of the [available Media Regions](https://www.twilio.com/docs/video/ip-addresses#group-rooms-media-servers). |
| `RecordingRules` | object |  | A collection of Recording Rules that describe how to include or exclude matching tracks for recording |
| `TranscriptionsConfiguration` | object |  | A collection of properties that describe transcription behaviour. If TranscribeParticipantsOnConnect is set to true and TranscriptionsConfiguration is not provided, default settings will be used. |
| `AudioOnly` | boolean |  | When set to true, indicates that the participants in the room will only publish audio. No video tracks will be allowed. |
| `MaxParticipantDuration` | integer |  | The maximum number of seconds a Participant can be connected to the room. The maximum possible value is 86400 seconds (24 hours). The default is 14400 seconds (4 hours). |
| `EmptyRoomTimeout` | integer |  | Configures how long (in minutes) a room will remain active after last participant leaves. Valid values range from 1 to 60 minutes (no fractions). |
| `UnusedRoomTimeout` | integer |  | Configures how long (in minutes) a room will remain active if no one joins. Valid values range from 1 to 60 minutes (no fractions). |
| `LargeRoom` | boolean |  | When set to true, indicated that this is the large room. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `video.v1.room` |
