# Twilio - Taskrouter 1.0.0 — TaskrouterV1TaskReservation

## GET /v1/Workspaces/{WorkspaceSid}/Tasks/{TaskSid}/Reservations

operationId: `ListTaskReservation`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskReservation resources to read. |
| `TaskSid` | path | string | yes | The SID of the reserved Task resource with the TaskReservation resources to read. |
| `ReservationStatus` | query | `task_reservation_enum_status` |  | Returns the list of reservations for a task with a specified ReservationStatus. Can be: `pending`, `accepted`, `rejected`, or `timeout`. |
| `WorkerSid` | query | string |  | The SID of the reserved Worker resource to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Workspaces/{WorkspaceSid}/Tasks/{TaskSid}/Reservations/{Sid}

operationId: `FetchTaskReservation`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskReservation resource to fetch. |
| `TaskSid` | path | string | yes | The SID of the reserved Task resource with the TaskReservation resource to fetch. |
| `Sid` | path | string | yes | The SID of the TaskReservation resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task.task_reservation` |

## POST /v1/Workspaces/{WorkspaceSid}/Tasks/{TaskSid}/Reservations/{Sid}

operationId: `UpdateTaskReservation`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the TaskReservation resources to update. |
| `TaskSid` | path | string | yes | The SID of the reserved Task resource with the TaskReservation resources to update. |
| `Sid` | path | string | yes | The SID of the TaskReservation resource to update. |
| `If-Match` | header | string |  | The If-Match HTTP request header |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ReservationStatus` | `task_reservation_enum_status` |  |  |
| `WorkerActivitySid` | string |  | The new worker activity SID if rejecting a reservation. |
| `Instruction` | string |  | The assignment instruction for reservation. |
| `DequeuePostWorkActivitySid` | string |  | The SID of the Activity resource to start after executing a Dequeue instruction. |
| `DequeueFrom` | string |  | The Caller ID of the call to the worker when executing a Dequeue instruction. |
| `DequeueRecord` | string |  | Whether to record both legs of a call when executing a Dequeue instruction or which leg to record. |
| `DequeueTimeout` | integer |  | Timeout for call when executing a Dequeue instruction. |
| `DequeueTo` | string |  | The Contact URI of the worker when executing a Dequeue instruction. Can be the URI of the Twilio Client, the SIP URI for Programmable SIP, or the [E.164](https://www.twilio.com/docs/glossary/what-e164) formatted phone number, depending on the destination. |
| `DequeueStatusCallbackUrl` | string (uri) |  | The Callback URL for completed call event when executing a Dequeue instruction. |
| `CallFrom` | string |  | The Caller ID of the outbound call when executing a Call instruction. |
| `CallRecord` | string |  | Whether to record both legs of a call when executing a Call instruction or which leg to record. |
| `CallTimeout` | integer |  | Timeout for call when executing a Call instruction. |
| `CallTo` | string |  | The Contact URI of the worker when executing a Call instruction. Can be the URI of the Twilio Client, the SIP URI for Programmable SIP, or the [E.164](https://www.twilio.com/docs/glossary/what-e164) formatted phone number, depending on the destination. |
| `CallUrl` | string (uri) |  | TwiML URI executed on answering the worker's leg as a result of the Call instruction. |
| `CallStatusCallbackUrl` | string (uri) |  | The URL to call for the completed call event when executing a Call instruction. |
| `CallAccept` | boolean |  | Whether to accept a reservation when executing a Call instruction. |
| `RedirectCallSid` | string |  | The Call SID of the call parked in the queue when executing a Redirect instruction. |
| `RedirectAccept` | boolean |  | Whether the reservation should be accepted when executing a Redirect instruction. |
| `RedirectUrl` | string (uri) |  | TwiML URI to redirect the call to when executing the Redirect instruction. |
| `To` | string |  | The Contact URI of the worker when executing a Conference instruction. Can be the URI of the Twilio Client, the SIP URI for Programmable SIP, or the [E.164](https://www.twilio.com/docs/glossary/what-e164) formatted phone number, depending on the destination. |
| `From` | string |  | The Caller ID of the call to the worker when executing a Conference instruction. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `POST` or `GET` and the default is `POST`. |
| `StatusCallbackEvent` | array of `task_reservation_enum_call_status` |  | The call progress events that we will send to `status_callback`. Can be: `initiated`, `ringing`, `answered`, or `completed`. |
| `Timeout` | integer |  | Timeout for call when executing a Conference instruction. |
| `Record` | boolean |  | Whether to record the participant and their conferences, including the time between conferences. The default is `false`. |
| `Muted` | boolean |  | Whether the agent is muted in the conference. The default is `false`. |
| `Beep` | string |  | Whether to play a notification beep when the participant joins or when to play a beep. Can be: `true`, `false`, `onEnter`, or `onExit`. The default value is `true`. |
| `StartConferenceOnEnter` | boolean |  | Whether to start the conference when the participant joins, if it has not already started. The default is `true`. If `false` and the conference has not started, the participant is muted and hears background music until another participant starts the conference. |
| `EndConferenceOnExit` | boolean |  | Whether to end the conference when the agent leaves. |
| `WaitUrl` | string (uri) |  | The URL we should call using the `wait_method` for the music to play while participants are waiting for the conference to start. The default value is the URL of our standard hold music. [Learn more about hold music](https://www.twilio.com/labs/twimlets/holdmusic). |
| `WaitMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `wait_url`. Can be `GET` or `POST` and the default is `POST`. When using a static audio file, this should be `GET` so that we can cache the file. |
| `EarlyMedia` | boolean |  | Whether to allow an agent to hear the state of the outbound call, including ringing or disconnect messages. The default is `true`. |
| `MaxParticipants` | integer |  | The maximum number of participants in the conference. Can be a positive integer from `2` to `250`. The default value is `250`. |
| `ConferenceStatusCallback` | string (uri) |  | The URL we should call using the `conference_status_callback_method` when the conference events in `conference_status_callback_event` occur. Only the value set by the first participant to join the conference is used. Subsequent `conference_status_callback` values are ignored. |
| `ConferenceStatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `conference_status_callback`. Can be: `GET` or `POST` and defaults to `POST`. |
| `ConferenceStatusCallbackEvent` | array of `task_reservation_enum_conference_event` |  | The conference status events that we will send to `conference_status_callback`. Can be: `start`, `end`, `join`, `leave`, `mute`, `hold`, `speaker`. |
| `ConferenceRecord` | string |  | Whether to record the conference the participant is joining or when to record the conference. Can be: `true`, `false`, `record-from-start`, and `do-not-record`. The default value is `false`. |
| `ConferenceTrim` | string |  | How to trim the leading and trailing silence from your recorded conference audio files. Can be: `trim-silence` or `do-not-trim` and defaults to `trim-silence`. |
| `RecordingChannels` | string |  | The recording channels for the final recording. Can be: `mono` or `dual` and the default is `mono`. |
| `RecordingStatusCallback` | string (uri) |  | The URL that we should call using the `recording_status_callback_method` when the recording status changes. |
| `RecordingStatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use when we call `recording_status_callback`. Can be: `GET` or `POST` and defaults to `POST`. |
| `ConferenceRecordingStatusCallback` | string (uri) |  | The URL we should call using the `conference_recording_status_callback_method` when the conference recording is available. |
| `ConferenceRecordingStatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `conference_recording_status_callback`. Can be: `GET` or `POST` and defaults to `POST`. |
| `Region` | string |  | The [region](https://support.twilio.com/hc/en-us/articles/223132167-How-global-low-latency-routing-and-region-selection-work-for-conferences-and-Client-calls) where we should mix the recorded audio. Can be:`us1`, `us2`, `ie1`, `de1`, `sg1`, `br1`, `au1`, or `jp1`. |
| `SipAuthUsername` | string |  | The SIP username used for authentication. |
| `SipAuthPassword` | string |  | The SIP password for authentication. |
| `DequeueStatusCallbackEvent` | array of string |  | The Call progress events sent via webhooks as a result of a Dequeue instruction. |
| `PostWorkActivitySid` | string |  | The new worker activity SID after executing a Conference instruction. |
| `SupervisorMode` | `task_reservation_enum_supervisor_mode` |  |  |
| `Supervisor` | string |  | The Supervisor SID/URI when executing the Supervise instruction. |
| `EndConferenceOnCustomerExit` | boolean |  | Whether to end the conference when the customer leaves. |
| `BeepOnCustomerEntrance` | boolean |  | Whether to play a notification beep when the customer joins. |
| `JitterBufferSize` | string |  | The jitter buffer size for conference. Can be: `small`, `medium`, `large`, `off`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.task.task_reservation` |
