# Twilio - Video 1.0.0 — schemas

## composition_enum_format

The container format of the composition's media files as specified in the POST request that created the Composition resource. See [POST Parameters](https://www.twilio.com/docs/video/api/compositions-resource#http-post-parameters) for more information.

Type: string enum: mp4, webm

## composition_enum_status

The status of the composition. Can be: `enqueued`, `processing`, `completed`, `deleted` or `failed`. `enqueued` is the initial state and indicates that the composition request has been received and is scheduled for processing; `processing` indicates the composition is being processed; `completed` indicates the composition has been completed and is available for download; `deleted` means the composition media has been deleted from the system, but its metadata is still available for 30 days; `failed` indicates the composition failed to execute the media processing task.

Type: string enum: enqueued, processing, completed, deleted, failed

## composition_hook_enum_format

The container format of the media files used by the compositions created by the composition hook. If `mp4` or `webm`, `audio_sources` must have one or more tracks and/or a `video_layout` element must contain a valid `video_sources` list, otherwise an error occurs.

Type: string enum: mp4, webm

## recording_enum_codec

The codec used to encode the track. Can be: `VP8`, `H264`, `OPUS`, and `PCMU`.

Type: string enum: VP8, H264, OPUS, PCMU

## recording_enum_format

Type: string enum: mka, mkv

## recording_enum_status

The status of the recording. Can be: `processing`, `completed`, or `deleted`. `processing` indicates the recording is still being captured; `completed` indicates the recording has been captured and is now available for download. `deleted` means the recording media has been deleted from the system, but its metadata is still available.

Type: string enum: processing, completed, deleted, failed

## recording_enum_type

The recording's media type. Can be: `audio` or `video`.

Type: string enum: audio, video, data

## room_enum_room_status

Type: string enum: in-progress, completed, failed

## room_enum_room_type

Type of room. Use `group` for new implementations. `go`, `peer-to-peer`, and `group-small` are deprecated.

Type: string enum: group, go, peer-to-peer, group-small

## room_enum_video_codec

Type: string enum: VP8, H264

## room_participant_anonymize_enum_status

The status of the Participant. Can be: `connected` or `disconnected`.

Type: string enum: connected, disconnected

## room_participant_enum_status

The status of the Participant. Can be: `connected` or `disconnected`.

Type: string enum: connected, disconnected, reconnecting

## room_participant_published_track_enum_kind

The track type. Can be: `audio`, `video` or `data`.

Type: string enum: audio, video, data

## room_participant_subscribed_track_enum_kind

The track type. Can be: `audio`, `video` or `data`.

Type: string enum: audio, video, data

## room_recording_enum_codec

The codec used for the recording. Can be: `VP8` or `H264`.

Type: string enum: VP8, H264, OPUS, PCMU

## room_recording_enum_format

Type: string enum: mka, mkv

## room_recording_enum_status

The status of the recording. Can be: `processing`, `completed`, or `deleted`. `processing` indicates the Recording is still being captured. `completed` indicates the Recording has been captured and is now available for download. `deleted` means the recording media has been deleted from the system, but its metadata is still available for historical purposes.

Type: string enum: processing, completed, deleted, failed

## room_recording_enum_type

The recording's media type. Can be: `audio` or `video`.

Type: string enum: audio, video, data

## room_sip_video_calls_enum_status

The status of the SIP video call.

Type: string enum: queued, ringing, in-progress, completed, busy, failed, no-answer, canceled

## room_sip_video_calls_enum_update_status

Set to `completed` to end the call.

Type: string enum: completed

## room_transcriptions_enum_status

The status of the transcriptions resource.

Type: string enum: started, stopped, failed

## video.v1.composition

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Composition resource. |
| `status` | `composition_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_completed` | string (date-time) |  | The date and time in GMT when the composition's media processing task finished, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_deleted` | string (date-time) |  | The date and time in GMT when the composition generated media was deleted, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sid` | string |  | The unique string that we created to identify the Composition resource. |
| `room_sid` | string |  | The SID of the Group Room that generated the audio and video tracks used in the composition. All media sources included in a composition must belong to the same Group Room. |
| `audio_sources` | array of string |  | The array of track names to include in the composition. The composition includes all audio sources specified in `audio_sources` except those specified in `audio_sources_excluded`. The track names in this property can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` includes tracks named `student` as well as `studentTeam`. |
| `audio_sources_excluded` | array of string |  | The array of track names to exclude from the composition. The composition includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this property can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` excludes `student` as well as `studentTeam`. This parameter can also be empty. |
| `video_layout` | object |  | An object that describes the video layout of the composition in terms of regions. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `resolution` | string |  | The dimensions of the video image in pixels expressed as columns (width) and rows (height). The string's format is `{width}x{height}`, such as `640x480`. |
| `trim` | boolean |  | Whether to remove intervals with no media, as specified in the POST request that created the composition. Compositions with `trim` enabled are shorter when the Room is created and no Participant joins for a while as well as if all the Participants leave the room and join later, because those gaps will be removed. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `format` | `composition_enum_format` |  |  |
| `bitrate` | integer |  | The average bit rate of the composition's media. |
| `size` | integer (int64) |  | The size of the composed media file in bytes. |
| `duration` | integer |  | The duration of the composition's media file in seconds. |
| `media_external_location` | string (uri) |  | The URL of the media file associated with the composition when stored externally. See [External S3 Compositions](/docs/video/api/external-s3-compositions) for more details. |
| `status_callback` | string (uri) |  | The URL called using the `status_callback_method` to send status information on every composition event. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method used to call `status_callback`. Can be: `POST` or `GET`, defaults to `POST`. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URL of the media file associated with the composition. |

## video.v1.composition_hook

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CompositionHook resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. Can be up to 100 characters long and must be unique within the account. |
| `enabled` | boolean |  | Whether the CompositionHook is active. When `true`, the CompositionHook is triggered for every completed Group Room on the account. When `false`, the CompositionHook is never triggered. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sid` | string |  | The unique string that we created to identify the CompositionHook resource. |
| `audio_sources` | array of string |  | The array of track names to include in the compositions created by the composition hook. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except those specified in `audio_sources_excluded`. The track names in this property can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` includes tracks named `student` as well as `studentTeam`. Please, be aware that either video_layout or audio_sources have to be provided to get a valid creation request |
| `audio_sources_excluded` | array of string |  | The array of track names to exclude from the compositions created by the composition hook. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this property can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` excludes `student` as well as `studentTeam`. This parameter can also be empty. |
| `video_layout` | object |  | A JSON object that describes the video layout of the composition in terms of regions as specified in the HTTP POST request that created the CompositionHook resource. See [POST Parameters](https://www.twilio.com/docs/video/api/compositions-resource#http-post-parameters) for more information. Please, be aware that either video_layout or audio_sources have to be provided to get a valid creation request |
| `resolution` | string |  | The dimensions of the video image in pixels expressed as columns (width) and rows (height). The string's format is `{width}x{height}`, such as `640x480`. |
| `trim` | boolean |  | Whether intervals with no media are clipped, as specified in the POST request that created the CompositionHook resource. Compositions with `trim` enabled are shorter when the Room is created and no Participant joins for a while as well as if all the Participants leave the room and join later, because those gaps will be removed. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `format` | `composition_hook_enum_format` |  |  |
| `status_callback` | string (uri) |  | The URL we call using the `status_callback_method` to send status information to your application. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be `POST` or `GET` and defaults to `POST`. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.composition_settings

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the CompositionSettings resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource and that will be shown in the console |
| `aws_credentials_sid` | string |  | The SID of the stored Credential resource. |
| `aws_s3_url` | string (uri) |  | The URL of the AWS S3 bucket where the compositions are stored. We only support DNS-compliant URLs like `https://documentation-example-twilio-bucket/compositions`, where `compositions` is the path in which you want the compositions to be stored. This URL accepts only URI-valid characters, as described in the [RFC 3986](https://tools.ietf.org/html/rfc3986#section-2). |
| `aws_storage_enabled` | boolean |  | Whether all compositions are written to the `aws_s3_url`. When `false`, all compositions are stored in our cloud. |
| `encryption_key_sid` | string |  | The SID of the Public Key resource used for encryption. |
| `encryption_enabled` | boolean |  | Whether all compositions are stored in an encrypted form. The default is `false`. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.recording

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Recording resource. |
| `status` | `recording_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sid` | string |  | The unique string that we created to identify the Recording resource. |
| `source_sid` | string |  | The SID of the recording source. For a Room Recording, this value is a `track_sid`. |
| `size` | integer (int64) |  | The size of the recorded track, in bytes. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `type` | `recording_enum_type` |  |  |
| `duration` | integer |  | The duration of the recording in seconds rounded to the nearest second. Sub-second tracks have a `Duration` property of 1 second |
| `container_format` | `recording_enum_format` |  |  |
| `codec` | `recording_enum_codec` |  |  |
| `grouping_sids` | object |  | A list of SIDs related to the recording. Includes the `room_sid` and `participant_sid`. |
| `track_name` | string |  | The name that was given to the source track of the recording. If no name is given, the `source_sid` is used. |
| `offset` | integer (int64) |  | The time in milliseconds elapsed between an arbitrary point in time, common to all group rooms, and the moment when the source room of this track started. This information provides a synchronization mechanism for recordings belonging to the same room. |
| `media_external_location` | string (uri) |  | The URL of the media file associated with the recording when stored externally. See [External S3 Recordings](/docs/video/api/external-s3-recordings) for more details. |
| `status_callback` | string (uri) |  | The URL called using the `status_callback_method` to send status information on every recording event. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method used to call `status_callback`. Can be: `POST` or `GET`, defaults to `POST`. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## video.v1.recording_settings

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the RecordingSettings resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource and show the user in the console |
| `aws_credentials_sid` | string |  | The SID of the stored Credential resource. |
| `aws_s3_url` | string (uri) |  | The URL of the AWS S3 bucket where the recordings are stored. We only support DNS-compliant URLs like `https://documentation-example-twilio-bucket/recordings`, where `recordings` is the path in which you want the recordings to be stored. This URL accepts only URI-valid characters, as described in the [RFC 3986](https://tools.ietf.org/html/rfc3986#section-2). |
| `aws_storage_enabled` | boolean |  | Whether all recordings are written to the `aws_s3_url`. When `false`, all recordings are stored in our cloud. |
| `encryption_key_sid` | string |  | The SID of the Public Key resource used for encryption. |
| `encryption_enabled` | boolean |  | Whether all recordings are stored in an encrypted form. The default is `false`. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.room

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that Twilio created to identify the Room resource. |
| `status` | `room_enum_room_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Room resource. |
| `enable_turn` | boolean |  | Deprecated, now always considered to be true. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the resource. It can be used as a `room_sid` in place of the resource's `sid` in the URL to address the resource, assuming it does not contain any [reserved characters](https://tools.ietf.org/html/rfc3986#section-2.2) that would need to be URL encoded. This value is unique for `in-progress` rooms. SDK clients can use this name to connect to the room. REST API clients can use this name in place of the Room SID to interact with the room as long as the room is `in-progress`. |
| `status_callback` | string (uri) |  | The URL Twilio calls using the `status_callback_method` to send status information to your application on every room event. See [Status Callbacks](https://www.twilio.com/docs/video/api/status-callbacks) for more info. |
| `status_callback_method` | string (http-method) enum: GET, POST |  | The HTTP method Twilio uses to call `status_callback`. Can be `POST` or `GET` and defaults to `POST`. |
| `end_time` | string (date-time) |  | The UTC end time of the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `duration` | integer |  | The duration of the room in seconds. |
| `type` | `room_enum_room_type` |  |  |
| `max_participants` | integer |  | The maximum number of concurrent Participants allowed in the room. |
| `max_participant_duration` | integer |  | The maximum number of seconds a Participant can be connected to the room. The maximum possible value is 86400 seconds (24 hours). The default is 14400 seconds (4 hours). |
| `max_concurrent_published_tracks` | integer |  | The maximum number of published audio, video, and data tracks all participants combined are allowed to publish in the room at the same time. Check [Programmable Video Limits](https://www.twilio.com/docs/video/programmable-video-limits) for more details. If it is set to 0 it means unconstrained. |
| `record_participants_on_connect` | boolean |  | Whether to start recording when Participants connect. |
| `video_codecs` | array of `room_enum_video_codec` |  | An array of the video codecs that are supported when publishing a track in the room. Can be: `VP8` and `H264`. |
| `media_region` | string |  | The region for the Room's media server. Can be one of the [available Media Regions](https://www.twilio.com/docs/video/ip-addresses#media-servers). |
| `audio_only` | boolean |  | When set to true, indicates that the participants in the room will only publish audio. No video tracks will be allowed. |
| `empty_room_timeout` | integer |  | Specifies how long (in minutes) a room will remain active after last participant leaves. Can be configured when creating a room via REST API. For Ad-Hoc rooms this value cannot be changed. |
| `unused_room_timeout` | integer |  | Specifies how long (in minutes) a room will remain active if no one joins. Can be configured when creating a room via REST API. For Ad-Hoc rooms this value cannot be changed. |
| `large_room` | boolean |  | Indicates if this is a large room. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## video.v1.room.room_participant

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the RoomParticipant resource. |
| `room_sid` | string |  | The SID of the participant's room. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the RoomParticipant resource. |
| `status` | `room_participant_enum_status` |  |  |
| `identity` | string |  | The application-defined string that uniquely identifies the resource's User within a Room. If a client joins with an existing Identity, the existing client is disconnected. See [access tokens](https://www.twilio.com/docs/video/tutorials/user-identity-access-tokens) and [limits](https://www.twilio.com/docs/video/programmable-video-limits) for more info. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `start_time` | string (date-time) |  | The time of participant connected to the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `end_time` | string (date-time) |  | The time when the participant disconnected from the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `duration` | integer |  | The duration in seconds that the participant was `connected`. Populated only after the participant is `disconnected`. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## video.v1.room.room_participant.room_participant_anonymize

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the RoomParticipant resource. |
| `room_sid` | string |  | The SID of the participant's room. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the RoomParticipant resource. |
| `status` | `room_participant_anonymize_enum_status` |  |  |
| `identity` | string |  | The SID of the participant. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `start_time` | string (date-time) |  | The time of participant connected to the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `end_time` | string (date-time) |  | The time when the participant disconnected from the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `duration` | integer |  | The duration in seconds that the participant was `connected`. Populated only after the participant is `disconnected`. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.room.room_participant.room_participant_published_track

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the RoomParticipantPublishedTrack resource. |
| `participant_sid` | string |  | The SID of the Participant resource with the published track. |
| `room_sid` | string |  | The SID of the Room resource where the track is published. |
| `name` | string |  | The track name. Must be no more than 128 characters, and be unique among the participant's published tracks. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `enabled` | boolean |  | Whether the track is enabled. |
| `kind` | `room_participant_published_track_enum_kind` |  |  |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.room.room_participant.room_participant_subscribe_rule

| Field | Type | Required | Description |
|---|---|---|---|
| `participant_sid` | string |  | The SID of the Participant resource for the Subscribe Rules. |
| `room_sid` | string |  | The SID of the Room resource for the Subscribe Rules |
| `rules` | array of object (subscribe-rule) |  | A collection of Subscribe Rules that describe how to include or exclude matching tracks. See the [Specifying Subscribe Rules](https://www.twilio.com/docs/video/api/track-subscriptions#specifying-sr) section for further information. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## video.v1.room.room_participant.room_participant_subscribed_track

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the RoomParticipantSubscribedTrack resource. |
| `participant_sid` | string |  | The SID of the participant that subscribes to the track. |
| `publisher_sid` | string |  | The SID of the participant that publishes the track. |
| `room_sid` | string |  | The SID of the room where the track is published. |
| `name` | string |  | The track name. Must have no more than 128 characters and be unique among the participant's published tracks. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `enabled` | boolean |  | Whether the track is enabled. |
| `kind` | `room_participant_subscribed_track_enum_kind` |  |  |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.room.room_recording

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the RoomRecording resource. |
| `status` | `room_recording_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sid` | string |  | The unique string that we created to identify the RoomRecording resource. |
| `source_sid` | string |  | The SID of the recording source. For a Room Recording, this value is a `track_sid`. |
| `size` | integer (int64) |  | The size of the recorded track in bytes. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `type` | `room_recording_enum_type` |  |  |
| `duration` | integer |  | The duration of the recording rounded to the nearest second. Sub-second duration tracks have a `duration` of 1 second |
| `container_format` | `room_recording_enum_format` |  |  |
| `codec` | `room_recording_enum_codec` |  |  |
| `grouping_sids` | object |  | A list of SIDs related to the Recording. Includes the `room_sid` and `participant_sid`. |
| `track_name` | string |  | The name that was given to the source track of the recording. If no name is given, the `source_sid` is used. |
| `offset` | integer (int64) |  | The time in milliseconds elapsed between an arbitrary point in time, common to all group rooms, and the moment when the source room of this track started. This information provides a synchronization mechanism for recordings belonging to the same room. |
| `media_external_location` | string (uri) |  | The URL of the media file associated with the recording when stored externally. See [External S3 Recordings](/docs/video/api/external-s3-recordings) for more details. |
| `room_sid` | string |  | The SID of the Room resource the recording is associated with. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## video.v1.room.room_recording_rule

| Field | Type | Required | Description |
|---|---|---|---|
| `room_sid` | string |  | The SID of the Room resource for the Recording Rules |
| `rules` | array of object (recording-rule) |  | A collection of Recording Rules that describe how to include or exclude matching tracks for recording |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## video.v1.room.room_sip_video_calls

| Field | Type | Required | Description |
|---|---|---|---|
| `ttid` | string |  | The unique string that identifies the SIP video call. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the SIP video call. |
| `room_sid` | string |  | The SID of the SIP video call's room. |
| `call_sid` | string |  | The SID of the SIP video call's associated call. |
| `identity` | string |  | The SIP participant's identity in the Room. Defaults to the `ttid` if not supplied in `Configuration.Identity`. |
| `status` | `room_sip_video_calls_enum_status` |  |  |
| `sip_response_code` | integer |  | The final SIP response code. Null if no final response was received. |
| `configuration` | object |  | The configuration supplied when creating the SIP video call. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `start_time` | string (date-time) |  | The time the SIP video call was answered in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `end_time` | string (date-time) |  | The time when the SIP video call ended in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `duration` | integer |  | The duration in seconds that the SIP video call was `in-progress`. Populated after the call ends. |
| `url` | string (uri) |  | The absolute URL of the resource. |

## video.v1.room.room_transcriptions

| Field | Type | Required | Description |
|---|---|---|---|
| `ttid` | string |  | The unique string that we created to identify the transcriptions resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Room resource. |
| `room_sid` | string |  | The SID of the transcriptions's room. |
| `source_sid` | string |  | The SID of the transcriptions's associated call. |
| `status` | `room_transcriptions_enum_status` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `start_time` | string (date-time) |  | The time of transcriptions connected to the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `end_time` | string (date-time) |  | The time when the transcriptions disconnected from the room in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#UTC) format. |
| `duration` | integer |  | The duration in seconds that the transcriptions were `connected`. Populated only after the transcriptions is `stopped`. |
| `url` | string (uri) |  | The absolute URL of the resource. |
| `configuration` | object |  | An JSON object that describes the video layout of the composition in terms of regions. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |

