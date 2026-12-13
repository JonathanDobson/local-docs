# Twilio - Video 1.0.0 — VideoV1CompositionHook

## GET /v1/CompositionHooks/{Sid}

operationId: `FetchCompositionHook`

Returns a single CompositionHook resource identified by a CompositionHook SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the CompositionHook resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.composition_hook` |

## POST /v1/CompositionHooks/{Sid}

operationId: `UpdateCompositionHook`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the CompositionHook resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource. It can be up to 100 characters long and it must be unique within the account. |
| `Enabled` | boolean |  | Whether the composition hook is active. When `true`, the composition hook will be triggered for every completed Group Room in the account. When `false`, the composition hook never triggers. |
| `VideoLayout` | object |  | A JSON object that describes the video layout of the composition hook in terms of regions. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `AudioSources` | array of string |  | An array of track names from the same group room to merge into the compositions created by the composition hook. Can include zero or more track names. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` includes tracks named `student` as well as `studentTeam`. |
| `AudioSourcesExcluded` | array of string |  | An array of track names to exclude. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` excludes `student` as well as `studentTeam`. This parameter can also be empty. |
| `Trim` | boolean |  | Whether to clip the intervals where there is no active media in the compositions triggered by the composition hook. The default is `true`. Compositions with `trim` enabled are shorter when the Room is created and no Participant joins for a while as well as if all the Participants leave the room and join later, because those gaps will be removed. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `Format` | `composition_hook_enum_format` |  |  |
| `Resolution` | string |  | A string that describes the columns (width) and rows (height) of the generated composed video in pixels. Defaults to `640x480`. The string's format is `{width}x{height}` where: * 16 <= `{width}` <= 1280 * 16 <= `{height}` <= 1280 * `{width}` * `{height}` <= 921,600 Typical values are: * HD = `1280x720` * PAL = `1024x576` * VGA = `640x480` * CIF = `320x240` Note that the `resolution` imposes an aspect ratio to the resulting composition. When the original video tracks are constrained by the aspect ratio, they are scaled to fit. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application on every composition event. If not provided, status callback events will not be dispatched. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `POST` or `GET` and the default is `POST`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.composition_hook` |

## DELETE /v1/CompositionHooks/{Sid}

operationId: `DeleteCompositionHook`

Delete a Recording CompositionHook resource identified by a `CompositionHook SID`.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the CompositionHook resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/CompositionHooks

operationId: `ListCompositionHook`

List of all Recording CompositionHook resources.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Enabled` | query | boolean |  | Read only CompositionHook resources with an `enabled` value that matches this parameter. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only CompositionHook resources created on or after this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) datetime with time zone. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only CompositionHook resources created before this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) datetime with time zone. |
| `FriendlyName` | query | string |  | Read only CompositionHook resources with friendly names that match this string. The match is not case sensitive and can include asterisk `*` characters as wildcard match. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/CompositionHooks

operationId: `CreateCompositionHook`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource. It can be up to 100 characters long and it must be unique within the account. |
| `Enabled` | boolean |  | Whether the composition hook is active. When `true`, the composition hook will be triggered for every completed Group Room in the account. When `false`, the composition hook will never be triggered. |
| `VideoLayout` | object |  | An object that describes the video layout of the composition hook in terms of regions. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `AudioSources` | array of string |  | An array of track names from the same group room to merge into the compositions created by the composition hook. Can include zero or more track names. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` includes tracks named `student` as well as `studentTeam`. |
| `AudioSourcesExcluded` | array of string |  | An array of track names to exclude. A composition triggered by the composition hook includes all audio sources specified in `audio_sources` except for those specified in `audio_sources_excluded`. The track names in this parameter can include an asterisk as a wild card character, which matches zero or more characters in a track name. For example, `student*` excludes `student` as well as `studentTeam`. This parameter can also be empty. |
| `Resolution` | string |  | A string that describes the columns (width) and rows (height) of the generated composed video in pixels. Defaults to `640x480`. The string's format is `{width}x{height}` where: * 16 <= `{width}` <= 1280 * 16 <= `{height}` <= 1280 * `{width}` * `{height}` <= 921,600 Typical values are: * HD = `1280x720` * PAL = `1024x576` * VGA = `640x480` * CIF = `320x240` Note that the `resolution` imposes an aspect ratio to the resulting composition. When the original video tracks are constrained by the aspect ratio, they are scaled to fit. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |
| `Format` | `composition_hook_enum_format` |  |  |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application on every composition event. If not provided, status callback events will not be dispatched. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `POST` or `GET` and the default is `POST`. |
| `Trim` | boolean |  | Whether to clip the intervals where there is no active media in the Compositions triggered by the composition hook. The default is `true`. Compositions with `trim` enabled are shorter when the Room is created and no Participant joins for a while as well as if all the Participants leave the room and join later, because those gaps will be removed. See [Specifying Video Layouts](https://www.twilio.com/docs/video/api/compositions-resource#specifying-video-layouts) for more info. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `video.v1.composition_hook` |
