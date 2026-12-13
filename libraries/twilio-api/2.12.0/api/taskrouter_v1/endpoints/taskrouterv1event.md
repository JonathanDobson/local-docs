# Twilio - Taskrouter 1.0.0 — TaskrouterV1Event

## GET /v1/Workspaces/{WorkspaceSid}/Events/{Sid}

operationId: `FetchEvent`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Event to fetch. |
| `Sid` | path | string | yes | The SID of the Event resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `taskrouter.v1.workspace.event` |

## GET /v1/Workspaces/{WorkspaceSid}/Events

operationId: `ListEvent`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `WorkspaceSid` | path | string | yes | The SID of the Workspace with the Events to read. Returns only the Events that pertain to the specified Workspace. |
| `EndDate` | query | string (date-time) |  | Only include Events that occurred on or before this date, specified in GMT as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date-time. |
| `EventType` | query | string |  | The type of Events to read. Returns only Events of the type specified. |
| `Minutes` | query | integer |  | The period of events to read in minutes. Returns only Events that occurred since this many minutes in the past. The default is `15` minutes. Task Attributes for Events occuring more 43,200 minutes ago will be redacted. |
| `ReservationSid` | query | string |  | The SID of the Reservation with the Events to read. Returns only Events that pertain to the specified Reservation. |
| `StartDate` | query | string (date-time) |  | Only include Events from on or after this date and time, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. Task Attributes for Events older than 30 days will be redacted. |
| `TaskQueueSid` | query | string |  | The SID of the TaskQueue with the Events to read. Returns only the Events that pertain to the specified TaskQueue. |
| `TaskSid` | query | string |  | The SID of the Task with the Events to read. Returns only the Events that pertain to the specified Task. |
| `WorkerSid` | query | string |  | The SID of the Worker with the Events to read. Returns only the Events that pertain to the specified Worker. |
| `WorkflowSid` | query | string |  | The SID of the Workflow with the Events to read. Returns only the Events that pertain to the specified Workflow. |
| `TaskChannel` | query | string |  | The TaskChannel with the Events to read. Returns only the Events that pertain to the specified TaskChannel. |
| `Sid` | query | string |  | The SID of the Event resource to read. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
