# Twilio - Taskrouter 1.0.0 — schemas

## task_enum_status

The current status of the Task's assignment. Can be: `pending`, `reserved`, `assigned`, `canceled`, `wrapping`, or `completed`.

Type: string enum: pending, reserved, assigned, canceled, completed, wrapping

## task_queue_enum_task_order

How Tasks will be assigned to Workers. Set this parameter to `LIFO` to assign most recently created Task first or `FIFO` to assign the oldest Task. Default is FIFO. [Click here](https://www.twilio.com/docs/taskrouter/queue-ordering-last-first-out-lifo) to learn more.

Type: string enum: FIFO, LIFO

## task_reservation_enum_call_status

Type: string enum: initiated, ringing, answered, completed

## task_reservation_enum_conference_event

Type: string enum: start, end, join, leave, mute, hold, speaker

## task_reservation_enum_status

The current status of the reservation. Can be: `pending`, `accepted`, `rejected`, or `timeout`.

Type: string enum: pending, accepted, rejected, timeout, canceled, rescinded, wrapping, completed

## task_reservation_enum_supervisor_mode

Type: string enum: monitor, whisper, barge

## taskrouter.v1.workspace

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workspace resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `default_activity_name` | string |  | The name of the default activity. |
| `default_activity_sid` | string |  | The SID of the Activity that will be used when new Workers are created in the Workspace. |
| `event_callback_url` | string (uri) |  | The URL we call when an event occurs. If provided, the Workspace will publish events to this URL, for example, to collect data for reporting. See [Workspace Events](https://www.twilio.com/docs/taskrouter/api/event) for more information. This parameter supports Twilio's [Webhooks (HTTP callbacks) Connection Overrides](https://www.twilio.com/docs/usage/webhooks/webhooks-connection-overrides). |
| `events_filter` | string |  | The list of Workspace events for which to call `event_callback_url`. For example, if `EventsFilter=task.created, task.canceled, worker.activity.update`, then TaskRouter will call event_callback_url only when a task is created, canceled, or a Worker activity is updated. |
| `friendly_name` | string |  | The string that you assigned to describe the Workspace resource. For example `Customer Support` or `2014 Election Campaign`. |
| `multi_task_enabled` | boolean |  | Whether multi-tasking is enabled. The default is `true`, which enables multi-tasking. Multi-tasking allows Workers to handle multiple Tasks simultaneously. When enabled (`true`), each Worker can receive parallel reservations up to the per-channel maximums defined in the Workers section. In single-tasking each Worker would only receive a new reservation when the previous task is completed. Learn more at [Multitasking](https://www.twilio.com/docs/taskrouter/multitasking). |
| `sid` | string |  | The unique string that we created to identify the Workspace resource. |
| `timeout_activity_name` | string |  | The name of the timeout activity. |
| `timeout_activity_sid` | string |  | The SID of the Activity that will be assigned to a Worker when a Task reservation times out without a response. |
| `prioritize_queue_order` | `workspace_enum_queue_order` |  |  |
| `url` | string (uri) |  | The absolute URL of the Workspace resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.activity

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Activity resource. |
| `available` | boolean |  | Whether the Worker is eligible to receive a Task when it occupies the Activity. A value of `true`, `1`, or `yes` indicates the Activity is available. All other values indicate that it is not. The value cannot be changed after the Activity is created. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `friendly_name` | string |  | The string that you assigned to describe the Activity resource. |
| `sid` | string |  | The unique string that we created to identify the Activity resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Activity. |
| `url` | string (uri) |  | The absolute URL of the Activity resource. |
| `links` | object (uri-map) |  |  |

## taskrouter.v1.workspace.event

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Event resource. |
| `actor_sid` | string |  | The SID of the resource that triggered the event. |
| `actor_type` | string |  | The type of resource that triggered the event. |
| `actor_url` | string (uri) |  | The absolute URL of the resource that triggered the event. |
| `description` | string |  | A description of the event. |
| `event_data` | object |  | Data about the event. For more information, see [Event types](https://www.twilio.com/docs/taskrouter/api/event#event-types). |
| `event_date` | string (date-time) |  | The time the event was sent, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `event_date_ms` | integer (int64) |  | The time the event was sent in milliseconds. |
| `event_type` | string |  | The identifier for the event. |
| `resource_sid` | string |  | The SID of the object the event is most relevant to, such as a TaskSid, ReservationSid, or a WorkerSid. |
| `resource_type` | string |  | The type of object the event is most relevant to, such as a Task, Reservation, or a Worker). |
| `resource_url` | string (uri) |  | The URL of the resource the event is most relevant to. |
| `sid` | string |  | The unique string that we created to identify the Event resource. |
| `source` | string |  | Where the Event originated. |
| `source_ip_address` | string |  | The IP from which the Event originated. |
| `url` | string (uri) |  | The absolute URL of the Event resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Event. |

## taskrouter.v1.workspace.task

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Task resource. |
| `age` | integer |  | The number of seconds since the Task was created. |
| `assignment_status` | `task_enum_status` |  |  |
| `attributes` | string |  | The JSON string with custom attributes of the work. **Note** If this property has been assigned a value, it will only be displayed in FETCH action that returns a single resource. Otherwise, it will be null. |
| `addons` | string |  | An object that contains the [Add-on](https://www.twilio.com/docs/add-ons) data for all installed Add-ons. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `task_queue_entered_date` | string (date-time) |  | The date and time in GMT when the Task entered the TaskQueue, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `priority` | integer |  | The current priority score of the Task as assigned to a Worker by the workflow. Tasks with higher priority values will be assigned before Tasks with lower values. |
| `reason` | string |  | The reason the Task was canceled or completed, if applicable. |
| `sid` | string |  | The unique string that we created to identify the Task resource. |
| `task_queue_sid` | string |  | The SID of the TaskQueue. |
| `task_queue_friendly_name` | string |  | The friendly name of the TaskQueue. |
| `task_channel_sid` | string |  | The SID of the TaskChannel. |
| `task_channel_unique_name` | string |  | The unique name of the TaskChannel. |
| `timeout` | integer |  | The amount of time in seconds that the Task can live before being assigned. |
| `workflow_sid` | string |  | The SID of the Workflow that is controlling the Task. |
| `workflow_friendly_name` | string |  | The friendly name of the Workflow that is controlling the Task. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Task. |
| `url` | string (uri) |  | The absolute URL of the Task resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |
| `virtual_start_time` | string (date-time) |  | The date and time in GMT indicating the ordering for routing of the Task specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `ignore_capacity` | boolean |  | A boolean that indicates if the Task should respect a Worker's capacity and availability during assignment. This field can only be used when the `RoutingTarget` field is set to a Worker SID. By setting `IgnoreCapacity` to a value of `true`, `1`, or `yes`, the Task will be routed to the Worker without respecting their capacity and availability. Any other value will enforce the Worker's capacity and availability. The default value of `IgnoreCapacity` is `true` when the `RoutingTarget` is set to a Worker SID. |
| `routing_target` | string |  | A SID of a Worker, Queue, or Workflow to route a Task to |

## taskrouter.v1.workspace.task.task_reservation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskReservation resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `reservation_status` | `task_reservation_enum_status` |  |  |
| `sid` | string |  | The unique string that we created to identify the TaskReservation resource. |
| `task_sid` | string |  | The SID of the reserved Task resource. |
| `worker_name` | string |  | The `friendly_name` of the Worker that is reserved. |
| `worker_sid` | string |  | The SID of the reserved Worker resource. |
| `workspace_sid` | string |  | The SID of the Workspace that this task is contained within. |
| `url` | string (uri) |  | The absolute URL of the TaskReservation reservation. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.task_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Task Channel resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `sid` | string |  | The unique string that we created to identify the Task Channel resource. |
| `unique_name` | string |  | An application-defined string that uniquely identifies the Task Channel, such as `voice` or `sms`. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Task Channel. |
| `channel_optimized_routing` | boolean |  | Whether the Task Channel will prioritize Workers that have been idle. When `true`, Workers that have been idle the longest are prioritized. |
| `url` | string (uri) |  | The absolute URL of the Task Channel resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.task_queue

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `assignment_activity_sid` | string |  | The SID of the Activity to assign Workers when a task is assigned for them. |
| `assignment_activity_name` | string |  | The name of the Activity to assign Workers when a task is assigned for them. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `max_reserved_workers` | integer |  | The maximum number of Workers to reserve for the assignment of a task in the queue. Can be an integer between 1 and 50, inclusive and defaults to 1. |
| `reservation_activity_sid` | string |  | The SID of the Activity to assign Workers once a task is reserved for them. |
| `reservation_activity_name` | string |  | The name of the Activity to assign Workers once a task is reserved for them. |
| `sid` | string |  | The unique string that we created to identify the TaskQueue resource. |
| `target_workers` | string |  | A string describing the Worker selection criteria for any Tasks that enter the TaskQueue. For example `'"language" == "spanish"'` If no TargetWorkers parameter is provided, Tasks will wait in the TaskQueue until they are either deleted or moved to another TaskQueue. Additional examples on how to describing Worker selection criteria below. Defaults to 1==1. |
| `task_order` | `task_queue_enum_task_order` |  |  |
| `url` | string (uri) |  | The absolute URL of the TaskQueue resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueue. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.task_queue.task_queue_bulk_real_time_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueue. |
| `task_queue_data` | array of |  | The real-time statistics for each requested TaskQueue SID. `task_queue_data` returns the following attributes: `task_queue_sid`: The SID of the TaskQueue from which these statistics were calculated. `total_available_workers`: The total number of Workers available for Tasks in the TaskQueue. `total_eligible_workers`: The total number of Workers eligible for Tasks in the TaskQueue, regardless of their Activity state. `total_tasks`: The total number of Tasks. `longest_task_waiting_age`: The age of the longest waiting Task. `longest_task_waiting_sid`: The SID of the longest waiting Task. `tasks_by_status`: The number of Tasks grouped by their current status. `tasks_by_priority`: The number of Tasks grouped by priority. `activity_statistics`: The number of current Workers grouped by Activity. |
| `task_queue_response_count` | integer |  | The number of TaskQueue statistics received in task_queue_data. |
| `url` | string (uri) |  | The absolute URL of the TaskQueue statistics resource. |

## taskrouter.v1.workspace.task_queue.task_queue_cumulative_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `avg_task_acceptance_time` | integer |  | The average time in seconds between Task creation and acceptance. |
| `start_time` | string (date-time) |  | The beginning of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `end_time` | string (date-time) |  | The end of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `reservations_created` | integer |  | The total number of Reservations created for Tasks in the TaskQueue. |
| `reservations_accepted` | integer |  | The total number of Reservations accepted for Tasks in the TaskQueue. |
| `reservations_rejected` | integer |  | The total number of Reservations rejected for Tasks in the TaskQueue. |
| `reservations_timed_out` | integer |  | The total number of Reservations that timed out for Tasks in the TaskQueue. |
| `reservations_canceled` | integer |  | The total number of Reservations canceled for Tasks in the TaskQueue. |
| `reservations_rescinded` | integer |  | The total number of Reservations rescinded. |
| `split_by_wait_time` | object |  | A list of objects that describe the number of Tasks canceled and reservations accepted above and below the thresholds specified in seconds. |
| `task_queue_sid` | string |  | The SID of the TaskQueue from which these statistics were calculated. |
| `wait_duration_until_accepted` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks accepted while in the TaskQueue. Calculation is based on the time when the Tasks were created. For transfers, the wait duration is counted from the moment ***the Task was created***, and not from when the transfer was initiated. |
| `wait_duration_until_canceled` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks canceled while in the TaskQueue. |
| `wait_duration_in_queue_until_accepted` | object |  | The relative wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks accepted while in the TaskQueue. Calculation is based on the time when the Tasks entered the TaskQueue. |
| `tasks_canceled` | integer |  | The total number of Tasks canceled in the TaskQueue. |
| `tasks_completed` | integer |  | The total number of Tasks completed in the TaskQueue. |
| `tasks_deleted` | integer |  | The total number of Tasks deleted in the TaskQueue. |
| `tasks_entered` | integer |  | The total number of Tasks entered into the TaskQueue. |
| `tasks_moved` | integer |  | The total number of Tasks that were moved from one queue to another. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueue. |
| `url` | string (uri) |  | The absolute URL of the TaskQueue statistics resource. |

## taskrouter.v1.workspace.task_queue.task_queue_real_time_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `activity_statistics` | array of |  | The number of current Workers by Activity. |
| `longest_task_waiting_age` | integer |  | The age of the longest waiting Task. |
| `longest_task_waiting_sid` | string |  | The SID of the longest waiting Task. |
| `longest_relative_task_age_in_queue` | integer |  | The relative age in the TaskQueue for the longest waiting Task. Calculation is based on the time when the Task entered the TaskQueue. |
| `longest_relative_task_sid_in_queue` | string |  | The Task SID of the Task waiting in the TaskQueue the longest. Calculation is based on the time when the Task entered the TaskQueue. |
| `task_queue_sid` | string |  | The SID of the TaskQueue from which these statistics were calculated. |
| `tasks_by_priority` | object |  | The number of Tasks by priority. For example: `{"0": "10", "99": "5"}` shows 10 Tasks at priority 0 and 5 at priority 99. |
| `tasks_by_status` | object |  | The number of Tasks by their current status. For example: `{"pending": "1", "reserved": "3", "assigned": "2", "completed": "5"}`. |
| `total_available_workers` | integer |  | The total number of Workers in the TaskQueue with an `available` status. Workers with an `available` status may already have active interactions or may have none. |
| `total_eligible_workers` | integer |  | The total number of Workers eligible for Tasks in the TaskQueue, independent of their Activity state. |
| `total_tasks` | integer |  | The total number of Tasks. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueue. |
| `url` | string (uri) |  | The absolute URL of the TaskQueue statistics resource. |

## taskrouter.v1.workspace.task_queue.task_queue_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the TaskQueue. |
| `realtime` | object |  | An object that contains the real-time statistics for the TaskQueue. |
| `task_queue_sid` | string |  | The SID of the TaskQueue from which these statistics were calculated. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueue. |
| `url` | string (uri) |  | The absolute URL of the TaskQueue statistics resource. |

## taskrouter.v1.workspace.task_queue.task_queues_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the TaskQueue resource. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the TaskQueues. |
| `realtime` | object |  | An object that contains the real-time statistics for the TaskQueues. |
| `task_queue_sid` | string |  | The SID of the TaskQueue from which these statistics were calculated. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the TaskQueues. |

## taskrouter.v1.workspace.worker

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `activity_name` | string |  | The `friendly_name` of the Worker's current Activity. |
| `activity_sid` | string |  | The SID of the Worker's current Activity. |
| `attributes` | string |  | The JSON string that describes the Worker. For example: `{ "email": "Bob@example.com", "phone": "+5095551234" }`. **Note** If this property has been assigned a value, it will only be displayed in FETCH actions that return a single resource. Otherwise, this property will be null, even if it has a value. This data is passed to the `assignment_callback_url` when TaskRouter assigns a Task to the Worker. |
| `available` | boolean |  | Whether the Worker is available to perform tasks. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_status_changed` | string (date-time) |  | The date and time in GMT of the last change to the Worker's activity specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. Used to calculate Workflow statistics. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. Friendly names are case insensitive, and unique within the TaskRouter Workspace. |
| `sid` | string |  | The unique string that we created to identify the Worker resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Worker. |
| `url` | string (uri) |  | The absolute URL of the Worker resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.worker.worker_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `assigned_tasks` | integer |  | The total number of Tasks assigned to Worker for the TaskChannel type. |
| `available` | boolean |  | Whether the Worker should receive Tasks of the TaskChannel type. |
| `available_capacity_percentage` | integer |  | The current percentage of capacity the TaskChannel has available. Can be a number between `0` and `100`. A value of `0` indicates that TaskChannel has no capacity available and a value of `100` means the Worker is available to receive any Tasks of this TaskChannel type. |
| `configured_capacity` | integer |  | The current configured capacity for the WorkerChannel. TaskRouter will not create any reservations after the assigned Tasks for the Worker reaches the value. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `sid` | string |  | The unique string that we created to identify the WorkerChannel resource. |
| `task_channel_sid` | string |  | The SID of the TaskChannel. |
| `task_channel_unique_name` | string |  | The unique name of the TaskChannel, such as `voice` or `sms`. |
| `worker_sid` | string |  | The SID of the Worker that contains the WorkerChannel. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the WorkerChannel. |
| `url` | string (uri) |  | The absolute URL of the WorkerChannel resource. |

## taskrouter.v1.workspace.worker.worker_instance_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the Worker. |
| `worker_sid` | string |  | The SID of the Worker that contains the WorkerChannel. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the WorkerChannel. |
| `url` | string (uri) |  | The absolute URL of the WorkerChannel statistics resource. |

## taskrouter.v1.workspace.worker.worker_reservation

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the WorkerReservation resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `reservation_status` | `worker_reservation_enum_status` |  |  |
| `sid` | string |  | The unique string that we created to identify the WorkerReservation resource. |
| `task_sid` | string |  | The SID of the reserved Task resource. |
| `worker_name` | string |  | The `friendly_name` of the Worker that is reserved. |
| `worker_sid` | string |  | The SID of the reserved Worker resource. |
| `workspace_sid` | string |  | The SID of the Workspace that this worker is contained within. |
| `url` | string (uri) |  | The absolute URL of the WorkerReservation resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.worker.worker_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `realtime` | object |  | An object that contains the real-time statistics for the Worker. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the Worker. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Worker. |
| `url` | string (uri) |  | The absolute URL of the Worker statistics resource. |

## taskrouter.v1.workspace.worker.workers_cumulative_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `start_time` | string (date-time) |  | The beginning of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `end_time` | string (date-time) |  | The end of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `activity_durations` | array of |  | The minimum, average, maximum, and total time (in seconds) that Workers spent in each Activity. |
| `reservations_created` | integer |  | The total number of Reservations that were created. |
| `reservations_accepted` | integer |  | The total number of Reservations that were accepted. |
| `reservations_rejected` | integer |  | The total number of Reservations that were rejected. |
| `reservations_timed_out` | integer |  | The total number of Reservations that were timed out. |
| `reservations_canceled` | integer |  | The total number of Reservations that were canceled. |
| `reservations_rescinded` | integer |  | The total number of Reservations that were rescinded. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workers. |
| `url` | string (uri) |  | The absolute URL of the Workers statistics resource. |

## taskrouter.v1.workspace.worker.workers_real_time_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Worker resource. |
| `activity_statistics` | array of |  | The number of current Workers by Activity. |
| `total_workers` | integer |  | The total number of Workers. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workers. |
| `url` | string (uri) |  | The absolute URL of the Workers statistics resource. |

## taskrouter.v1.workspace.workflow

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workflow resource. |
| `assignment_callback_url` | string (uri) |  | The URL that we call when a task managed by the Workflow is assigned to a Worker. See Assignment Callback URL for more information. |
| `configuration` | string |  | A JSON string that contains the Workflow's configuration. See [Configuring Workflows](https://www.twilio.com/docs/taskrouter/workflow-configuration) for more information. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `document_content_type` | string |  | The MIME type of the document. |
| `fallback_assignment_callback_url` | string (uri) |  | The URL that we call when a call to the `assignment_callback_url` fails. |
| `friendly_name` | string |  | The string that you assigned to describe the Workflow resource. For example, `Customer Support` or `2014 Election Campaign`. |
| `sid` | string |  | The unique string that we created to identify the Workflow resource. |
| `task_reservation_timeout` | integer |  | How long TaskRouter will wait for a confirmation response from your application after it assigns a Task to a Worker. Can be up to `86,400` (24 hours) and the default is `120`. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workflow. |
| `url` | string (uri) |  | The absolute URL of the Workflow resource. |
| `links` | object (uri-map) |  | The URLs of related resources. |

## taskrouter.v1.workspace.workflow.workflow_cumulative_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workflow resource. |
| `avg_task_acceptance_time` | integer |  | The average time in seconds between Task creation and acceptance. |
| `start_time` | string (date-time) |  | The beginning of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `end_time` | string (date-time) |  | The end of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `reservations_created` | integer |  | The total number of Reservations that were created for Workers. |
| `reservations_accepted` | integer |  | The total number of Reservations accepted by Workers. |
| `reservations_rejected` | integer |  | The total number of Reservations that were rejected. |
| `reservations_timed_out` | integer |  | The total number of Reservations that were timed out. |
| `reservations_canceled` | integer |  | The total number of Reservations that were canceled. |
| `reservations_rescinded` | integer |  | The total number of Reservations that were rescinded. |
| `split_by_wait_time` | object |  | A list of objects that describe the number of Tasks canceled and reservations accepted above and below the thresholds specified in seconds. |
| `wait_duration_until_accepted` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks that were accepted. |
| `wait_duration_until_canceled` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks that were canceled. |
| `tasks_canceled` | integer |  | The total number of Tasks that were canceled. |
| `tasks_completed` | integer |  | The total number of Tasks that were completed. |
| `tasks_entered` | integer |  | The total number of Tasks that entered the Workflow. |
| `tasks_deleted` | integer |  | The total number of Tasks that were deleted. |
| `tasks_moved` | integer |  | The total number of Tasks that were moved from one queue to another. |
| `tasks_timed_out_in_workflow` | integer |  | The total number of Tasks that were timed out of their Workflows (and deleted). |
| `workflow_sid` | string |  | Returns the list of Tasks that are being controlled by the Workflow with the specified Sid value. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workflow. |
| `url` | string (uri) |  | The absolute URL of the Workflow statistics resource. |

## taskrouter.v1.workspace.workflow.workflow_real_time_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workflow resource. |
| `longest_task_waiting_age` | integer |  | The age of the longest waiting Task. |
| `longest_task_waiting_sid` | string |  | The SID of the longest waiting Task. |
| `tasks_by_priority` | object |  | The number of Tasks by priority. For example: `{"0": "10", "99": "5"}` shows 10 Tasks at priority 0 and 5 at priority 99. |
| `tasks_by_status` | object |  | The number of Tasks by their current status. For example: `{"pending": "1", "reserved": "3", "assigned": "2", "completed": "5"}`. |
| `total_tasks` | integer |  | The total number of Tasks. |
| `workflow_sid` | string |  | Returns the list of Tasks that are being controlled by the Workflow with the specified SID value. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workflow. |
| `url` | string (uri) |  | The absolute URL of the Workflow statistics resource. |

## taskrouter.v1.workspace.workflow.workflow_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workflow resource. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the Workflow. |
| `realtime` | object |  | An object that contains the real-time statistics for the Workflow. |
| `workflow_sid` | string |  | Returns the list of Tasks that are being controlled by the Workflow with the specified SID value. |
| `workspace_sid` | string |  | The SID of the Workspace that contains the Workflow. |
| `url` | string (uri) |  | The absolute URL of the Workflow statistics resource. |

## taskrouter.v1.workspace.workspace_cumulative_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workspace resource. |
| `avg_task_acceptance_time` | integer |  | The average time in seconds between Task creation and acceptance. |
| `start_time` | string (date-time) |  | The beginning of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `end_time` | string (date-time) |  | The end of the interval during which these statistics were calculated, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `reservations_created` | integer |  | The total number of Reservations that were created for Workers. |
| `reservations_accepted` | integer |  | The total number of Reservations accepted by Workers. |
| `reservations_rejected` | integer |  | The total number of Reservations that were rejected. |
| `reservations_timed_out` | integer |  | The total number of Reservations that were timed out. |
| `reservations_canceled` | integer |  | The total number of Reservations that were canceled. |
| `reservations_rescinded` | integer |  | The total number of Reservations that were rescinded. |
| `split_by_wait_time` | object |  | A list of objects that describe the number of Tasks canceled and reservations accepted above and below the thresholds specified in seconds. |
| `wait_duration_until_accepted` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks that were accepted. |
| `wait_duration_until_canceled` | object |  | The wait duration statistics (`avg`, `min`, `max`, `total`) for Tasks that were canceled. |
| `tasks_canceled` | integer |  | The total number of Tasks that were canceled. |
| `tasks_completed` | integer |  | The total number of Tasks that were completed. |
| `tasks_created` | integer |  | The total number of Tasks created. |
| `tasks_deleted` | integer |  | The total number of Tasks that were deleted. |
| `tasks_moved` | integer |  | The total number of Tasks that were moved from one queue to another. |
| `tasks_timed_out_in_workflow` | integer |  | The total number of Tasks that were timed out of their Workflows (and deleted). |
| `workspace_sid` | string |  | The SID of the Workspace. |
| `url` | string (uri) |  | The absolute URL of the Workspace statistics resource. |

## taskrouter.v1.workspace.workspace_real_time_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workspace resource. |
| `activity_statistics` | array of |  | The number of current Workers by Activity. |
| `longest_task_waiting_age` | integer |  | The age of the longest waiting Task. |
| `longest_task_waiting_sid` | string |  | The SID of the longest waiting Task. |
| `tasks_by_priority` | object |  | The number of Tasks by priority. For example: `{"0": "10", "99": "5"}` shows 10 Tasks at priority 0 and 5 at priority 99. |
| `tasks_by_status` | object |  | The number of Tasks by their current status. For example: `{"pending": "1", "reserved": "3", "assigned": "2", "completed": "5"}`. |
| `total_tasks` | integer |  | The total number of Tasks. |
| `total_workers` | integer |  | The total number of Workers in the Workspace. |
| `workspace_sid` | string |  | The SID of the Workspace. |
| `url` | string (uri) |  | The absolute URL of the Workspace statistics resource. |

## taskrouter.v1.workspace.workspace_statistics

| Field | Type | Required | Description |
|---|---|---|---|
| `realtime` | object |  | An object that contains the real-time statistics for the Workspace. |
| `cumulative` | object |  | An object that contains the cumulative statistics for the Workspace. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Workspace resource. |
| `workspace_sid` | string |  | The SID of the Workspace. |
| `url` | string (uri) |  | The absolute URL of the Workspace statistics resource. |

## worker_reservation_enum_call_status

Type: string enum: initiated, ringing, answered, completed

## worker_reservation_enum_conference_event

Type: string enum: start, end, join, leave, mute, hold, speaker

## worker_reservation_enum_status

The current status of the reservation. Can be: `pending`, `accepted`, `rejected`, `timeout`, `canceled`, or `rescinded`.

Type: string enum: pending, accepted, rejected, timeout, canceled, rescinded, wrapping, completed

## workspace_enum_queue_order

The type of TaskQueue to prioritize when Workers are receiving Tasks from both types of TaskQueues. Can be: `LIFO` or `FIFO` and the default is `FIFO`. For more information, see [Queue Ordering](https://www.twilio.com/docs/taskrouter/queue-ordering-last-first-out-lifo).

Type: string enum: FIFO, LIFO

