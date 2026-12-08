# Twilio - Video 1.0.0 — VideoV1Recording

## GET /v1/Recordings/{Sid}

operationId: `FetchRecording`

Returns a single Recording resource identified by a Recording SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Recording resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.recording` |

## DELETE /v1/Recordings/{Sid}

operationId: `DeleteRecording`

Delete a Recording resource identified by a Recording SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Recording resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Recordings

operationId: `ListRecording`

List of all Track recordings.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `recording_enum_status` |  | Read only the recordings that have this status. Can be: `processing`, `completed`, or `deleted`. |
| `SourceSid` | query | string |  | Read only the recordings that have this `source_sid`. |
| `GroupingSid` | query | array of string |  | Read only recordings with this `grouping_sid`, which may include a `participant_sid` and/or a `room_sid`. |
| `DateCreatedAfter` | query | string (date-time) |  | Read only recordings that started on or after this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time with time zone. |
| `DateCreatedBefore` | query | string (date-time) |  | Read only recordings that started before this [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time with time zone, given as `YYYY-MM-DDThh:mm:ss+\|-hh:mm` or `YYYY-MM-DDThh:mm:ssZ`. |
| `MediaType` | query | `recording_enum_type` |  | Read only recordings that have this media type. Can be either `audio` or `video`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
