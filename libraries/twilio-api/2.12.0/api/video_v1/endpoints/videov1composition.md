# Twilio - Video 1.0.0 — VideoV1Composition

## GET /v1/Compositions/{Sid}

operationId: `FetchComposition`

Returns a single Composition resource identified by a Composition SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Composition resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.composition` |

## DELETE /v1/Compositions/{Sid}

operationId: `DeleteComposition`

Delete a Recording Composition resource identified by a Composition SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Composition resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Compositions

operationId: `ListComposition`

List of all Recording compositions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `composition_enum_status` |  | Read only Composition resources with this status. Can be: `enqueued`, `processing`, `completed`, `deleted`, or `failed`. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only Composition resources created on or after this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time with time zone. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only Composition resources created before this ISO 8601 date-time with time zone. |
| `RoomSid` | query | string |  | Read only Composition resources with this Room SID. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Compositions

operationId: `CreateComposition`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `RoomSid` | string | yes | The SID of the Group Room with the media tracks to be used as composition sources. |
| `VideoLayout` | object |  | An object that describes the video layout of the composition in terms of regions. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. Please, be aware that either video_layout or audio_sources have to be provided to get a valid creation request |
| `AudioSources` | array of string |  | An array of track names from the same group room to merge into the new composition. Can include zero or more track names. The new composition includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which will match zero or more characters in a track name. For example, `student*` includes `student` as well as `studentTeam`. Please, be aware that either video_layout or audio_sources have to be provided to get a valid creation request |
| `AudioSourcesExcluded` | array of string |  | An array of track names to exclude. The new composition includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which will match zero or more characters in a track name. For example, `student*` excludes `student` as well as `studentTeam`. This parameter can also be empty. |
| `Resolution` | string |  | A string that describes the columns (width) and rows (height) of the generated composed video in pixels. Defaults to `640x480`. The string's format is `{width}x{height}` where: * 16 <= `{width}` <= 1280 * 16 <= `{height}` <= 1280 * `{width}` * `{height}` <= 921,600 Typical values are: * HD = `1280x720` * PAL = `1024x576` * VGA = `640x480` * CIF = `320x240` Note that the `resolution` imposes an aspect ratio to the resulting composition. When the original video tracks are constrained by the aspect ratio, they are scaled to fit. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `Format` | `composition_enum_format` |  |  |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application on every composition event. If not provided, status callback events will not be dispatched. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `POST` or `GET` and the default is `POST`. |
| `Trim` | boolean |  | Whether to clip the intervals where there is no active media in the composition. The default is `true`. Compositions with `trim` enabled are shorter when the Room is created and no Participant joins for a while as well as if all the Participants leave the room and join later, because those gaps will be removed. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `video.v1.composition` |
