# Twilio - Api 1.0.0 — Api20100401ConferenceRecording

## GET /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings.json

operationId: `ListConferenceRecording`

Retrieve a list of recordings belonging to the call used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Conference Recording resources to read. |
| `ConferenceSid` | path | string | yes | The Conference SID that identifies the conference associated with the recording to read. |
| `DateCreated` | query | string (date) |  | The `date_created` value, specified as `YYYY-MM-DD`, of the resources to read. You can also specify inequality: `DateCreated<=YYYY-MM-DD` will return recordings generated at or before midnight on a given date, and `DateCreated>=YYYY-MM-DD` returns recordings generated at or after midnight on a date. |
| `DateCreated<` | query | string (date) |  | The `date_created` value, specified as `YYYY-MM-DD`, of the resources to read. You can also specify inequality: `DateCreated<=YYYY-MM-DD` will return recordings generated at or before midnight on a given date, and `DateCreated>=YYYY-MM-DD` returns recordings generated at or after midnight on a date. |
| `DateCreated>` | query | string (date) |  | The `date_created` value, specified as `YYYY-MM-DD`, of the resources to read. You can also specify inequality: `DateCreated<=YYYY-MM-DD` will return recordings generated at or before midnight on a given date, and `DateCreated>=YYYY-MM-DD` returns recordings generated at or after midnight on a date. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings/{Sid}.json

operationId: `FetchConferenceRecording`

Fetch an instance of a recording for a call

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Conference Recording resource to fetch. |
| `ConferenceSid` | path | string | yes | The Conference SID that identifies the conference associated with the recording to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Conference Recording resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.conference.conference_recording` |

## POST /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings/{Sid}.json

operationId: `UpdateConferenceRecording`

Changes the status of the recording to paused, stopped, or in-progress. Note: To use `Twilio.CURRENT`, pass it as recording sid.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Conference Recording resource to update. |
| `ConferenceSid` | path | string | yes | The Conference SID that identifies the conference associated with the recording to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Conference Recording resource to update. Use `Twilio.CURRENT` to reference the current active recording. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `conference_recording_enum_status` | yes |  |
| `PauseBehavior` | string |  | Whether to record during a pause. Can be: `skip` or `silence` and the default is `silence`. `skip` does not record during the pause period, while `silence` will replace the actual audio of the call with silence during the pause period. This parameter only applies when setting `status` is set to `paused`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.conference.conference_recording` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings/{Sid}.json

operationId: `DeleteConferenceRecording`

Delete a recording from your account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Conference Recording resources to delete. |
| `ConferenceSid` | path | string | yes | The Conference SID that identifies the conference associated with the recording to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Conference Recording resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
